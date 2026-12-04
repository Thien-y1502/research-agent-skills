#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

VALID_TRACKS = {
    'classical-data-qml','qdl-qnn','quantum-kernel','quantum-native-learning',
    'ai-for-quantum','qec-ftqc-ai','quantum-scientific-computing',
    'quantum-inspired','quantum-security'
}
VALID_EVIDENCE = {'E0_THEORY','E1_SIMULATION','E2_HARDWARE_POC','E3_REALISTIC_TASK','E4_DOMAIN_VALIDATION','E5_PRACTICAL_ADVANTAGE','E6_OPERATIONAL_DEPLOYMENT'}
VALID_ADVANTAGE = {None,'asymptotic_complexity','query_complexity','sample_complexity','memory','wall_clock','energy','accuracy_under_fixed_resource','scientific_fidelity','domain_metric'}


def validate(data):
    errors, warnings = [], []
    req = ['quantum_track','evidence_level','advantage_claim','advantage_type','quality_target','task','data_type','access_model','encoding_state_preparation','resources','cost_components','classical_frontier','claim_boundaries']
    errors += require_keys(data, req)
    if errors:
        return errors, warnings
    track = data.get('quantum_track')
    if track not in VALID_TRACKS:
        errors.append(f'Invalid quantum_track: {track!r}.')
    if data.get('evidence_level') not in VALID_EVIDENCE:
        errors.append(f'Invalid evidence_level: {data.get("evidence_level")!r}.')
    if data.get('advantage_type') not in VALID_ADVANTAGE:
        errors.append(f'Invalid advantage_type: {data.get("advantage_type")!r}.')
    access = data.get('access_model')
    errors += require_keys(access, ['input_access','state_copies','oracle_access','quantum_memory','coherent_access','access_assumptions'], 'access_model')
    esp = data.get('encoding_state_preparation')
    errors += require_keys(esp, ['encoding','state_preparation_method','preprocessing','loading_cost_included','unrealistic_oracle_or_qram_assumptions'], 'encoding_state_preparation')
    resources = data.get('resources')
    resource_keys = ['physical_qubits','logical_qubits','circuit_depth','two_qubit_gates','parameters','shots_per_observable','total_shots','measurement_bases','noise_model','mitigation','qec','backend','backend_date','transpilation','gradient_method','gradient_variance_diagnostics','quantum_calls']
    errors += require_keys(resources, resource_keys, 'resources')
    cost = data.get('cost_components')
    errors += require_keys(cost, ['encode','state_prep','quantum','shots','mitigation_or_qec','classical','io','units'], 'cost_components')
    frontier = data.get('classical_frontier')
    errors += require_keys(frontier, ['comparators','best_known_comparator','same_task_comparator','same_information_access','dequantization_checked','tensor_network_checked','end_to_end_cost_included'], 'classical_frontier')
    if isinstance(frontier, dict):
        if not nonempty(frontier.get('best_known_comparator')) or not nonempty(frontier.get('comparators')):
            errors.append('classical_frontier requires explicit comparator(s).')
    if data.get('advantage_claim') is True:
        if not nonempty(data.get('advantage_type')):
            errors.append('advantage_type is required when advantage_claim=true.')
        if data.get('evidence_level') not in {'E5_PRACTICAL_ADVANTAGE','E6_OPERATIONAL_DEPLOYMENT','E0_THEORY'}:
            warnings.append('Advantage claim is paired with an evidence level below practical advantage; scope the claim carefully.')
        for flag in ['same_task_comparator','same_information_access','dequantization_checked','end_to_end_cost_included']:
            if isinstance(frontier, dict) and frontier.get(flag) is not True:
                errors.append(f'classical_frontier.{flag} must be true for an advantage claim.')
        if isinstance(esp, dict) and esp.get('loading_cost_included') is not True:
            errors.append('encoding_state_preparation.loading_cost_included must be true for an advantage claim.')
    if track == 'quantum-native-learning' and isinstance(access, dict):
        if access.get('input_access') == 'classical_samples':
            errors.append('quantum-native-learning cannot use classical_samples as the only input access model.')
    if track in {'classical-data-qml','qdl-qnn','quantum-kernel'} and isinstance(resources, dict):
        if resources.get('backend') in {None,''}:
            errors.append('resources.backend is required for QML/QDL.')
        if resources.get('total_shots') in {None,''}:
            warnings.append('total_shots is not recorded; finite-shot/resource claims require explicit shot accounting.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('quantum_ledger_json')
    args = ap.parse_args()
    return finish(*validate(load_json(args.quantum_ledger_json)))


if __name__ == '__main__':
    fail_closed(main)

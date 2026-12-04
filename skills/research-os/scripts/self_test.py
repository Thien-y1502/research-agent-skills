#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Fast integration self-tests for deterministic Research OS components."""
import hashlib
import json
import subprocess
import sys
sys.dont_write_bytecode = True
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import audit_skill_integrity
import audit_tex_style
import audit_crossrefs
import audit_flat_package
import audit_bib
import audit_manuscript_structure
import audit_no_placeholders
import audit_provenance_against_tex
import validate_research_state
import validate_literature_ledger
import validate_novelty_ledger
import validate_assumption_ledger
import validate_formula_code_map
import validate_data_audit
import validate_experiment_contract
import validate_result_forensics
import validate_iteration_log
import validate_claim_ledger
import validate_citation_ledger
import validate_quantum_ledger
import validate_figure_table_provenance
import validate_manuscript_map
import validate_reproducibility_manifest
import validate_peer_review_claim_map
import validate_venue_profile
import validate_colab_notebook
import audit_notebook_code
import validate_result_package
import validate_top_conf_gate


def load_asset(name):
    return json.loads((SKILL / 'assets' / name).read_text(encoding='utf-8'))


def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def assert_ok(name, result):
    errors, warnings = result
    assert not errors, (name, errors, warnings)


def assert_bad(name, result):
    errors, warnings = result
    assert errors, (name, 'expected errors but validator passed', warnings)


def canonical_hash(obj):
    text = json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True)
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def make_final_state(path):
    d = load_asset('research_state.template.json')
    d['novelty_state'] = 'SURVIVES_DOCUMENTED_SEARCH_BOUNDARY'
    for k in d['stages']:
        d['stages'][k] = 'FROZEN'
    d['stages']['execution'] = 'FROZEN'
    d['blocking_issues'] = []
    d['required_human_actions'] = []
    write_json(path, d)


def make_valid_manuscript(root):
    root.mkdir(parents=True, exist_ok=True)
    (root / 'fig01.pdf').write_bytes(b'%PDF-1.4\n% fixture\n')
    (root / 'references.bib').write_text(
        '@article{Author2026, title={A Verified Journal Article}, author={Author, A.}, year={2026}, journal={Journal of Example Research}, doi={10.1000/example}}\n',
        encoding='utf-8',
    )
    (root / 'main.tex').write_text(
        r'''\documentclass{article}
\usepackage{graphicx}
\begin{document}
\begin{abstract}
A constrained estimation problem is examined under a fixed evaluation protocol. A variance-aware estimator is evaluated against a matched reference method. The resulting evidence is interpreted within the registered data and resource conditions.
\end{abstract}
\section{Introduction}
The scientific setting requires a representation that preserves the target constraint under finite observations. Prior evidence motivates the comparison~\cite{Author2026}. The architecture illustrated in Figure~\ref{fig:main} summarizes the information path used by the estimator.
\begin{figure}[t]
\centering\includegraphics[width=.65\linewidth]{fig01.pdf}
\caption{Information path used by the estimator under the evaluated setting.}\label{fig:main}
\end{figure}
A scalar objective is defined by
\begin{equation}
J(x)=x^2.\label{eq:objective}
\end{equation}
The objective in Equation~\eqref{eq:objective} determines the optimization target.
\section{Method}
The estimator receives the observed state and returns a constrained scalar prediction. The transformation preserves the registered input domain and exposes the mechanism evaluated by the ablation.
\section{Results}
The matched comparison provides the primary estimate together with uncertainty at the independent experimental unit. The observed difference remains limited to the evaluated population and protocol.
\section{Conclusion}
The collected evidence supports the scoped comparative claim under the registered assumptions. Broader deployment and causal conclusions remain outside the evaluated scope.
\bibliographystyle{plain}\bibliography{references}
\end{document}
''',
        encoding='utf-8',
    )


def main():
    assert_ok('skill integrity', audit_skill_integrity.validate(SKILL))

    assert_ok('top conf gate template', validate_top_conf_gate.validate(load_asset('top_conf_gate_record.template.json')))
    topconf = load_asset('top_conf_gate_record.template.json')
    topconf['gates']['G8_venue_submission'] = 'PASS'
    assert_bad('top conf unverified gate cannot pass', validate_top_conf_gate.validate(topconf))

    template_checks = [
        ('research state', validate_research_state.validate(load_asset('research_state.template.json'))),
        ('literature ledger', validate_literature_ledger.validate(load_asset('literature_ledger.template.json'))),
        ('novelty ledger', validate_novelty_ledger.validate(load_asset('novelty_ledger.template.json'))),
        ('assumptions', validate_assumption_ledger.validate(load_asset('assumption_ledger.template.json'))),
        ('formula-code map', validate_formula_code_map.validate(load_asset('formula_code_map.template.json'))),
        ('data audit', validate_data_audit.validate(load_asset('data_audit.template.json'))),
        ('experiment contract', validate_experiment_contract.validate(load_asset('experiment_contract.template.json'))),
        ('result forensics', validate_result_forensics.validate(load_asset('result_forensics.template.json'))),
        ('iteration log', validate_iteration_log.validate(load_asset('iteration_log.template.json'))),
        ('claim ledger', validate_claim_ledger.validate(load_asset('claim_ledger.template.json'))),
        ('citation ledger', validate_citation_ledger.validate(load_asset('citation_ledger.template.json'))),
        ('quantum ledger', validate_quantum_ledger.validate(load_asset('quantum_ledger.template.json'))),
        ('figure/table provenance', validate_figure_table_provenance.validate(load_asset('figure_table_provenance.template.json'))),
        ('manuscript map', validate_manuscript_map.validate(load_asset('manuscript_map.template.json'))),
        ('reproducibility', validate_reproducibility_manifest.validate(load_asset('reproducibility_manifest.template.json'))),
        ('peer review map', validate_peer_review_claim_map.validate(load_asset('peer_review_claim_map.template.json'))),
        ('venue planning', validate_venue_profile.validate(load_asset('venue_profile.template.json'), False)),
        ('notebook code syntax', audit_notebook_code.validate(SKILL / 'assets/colab_resume_template.ipynb')),
        ('colab template', validate_colab_notebook.validate(SKILL / 'assets/colab_resume_template.ipynb', True)),
    ]
    for name, result in template_checks:
        assert_ok(name, result)
    assert_bad('colab template cannot be delivery', validate_colab_notebook.validate(SKILL / 'assets/colab_resume_template.ipynb', False))

    with tempfile.TemporaryDirectory() as td0:
        td = Path(td0)
        valid = td / 'valid'
        make_valid_manuscript(valid)
        assert_ok('tex style', audit_tex_style.validate(valid / 'main.tex'))
        assert_ok('crossrefs', audit_crossrefs.validate(valid / 'main.tex'))
        assert_ok('package layout', audit_flat_package.validate(valid, flat=True))
        assert_ok('bib', audit_bib.validate(valid / 'references.bib'))
        assert_ok('manuscript structure', audit_manuscript_structure.validate(valid / 'main.tex'))
        assert_ok('placeholders', audit_no_placeholders.validate(valid / 'main.tex'))
        prov = load_asset('figure_table_provenance.template.json')
        provp = td / 'prov.json'
        write_json(provp, prov)
        assert_ok('provenance ledger', validate_figure_table_provenance.validate(prov))
        assert_ok('provenance vs tex', audit_provenance_against_tex.validate(valid / 'main.tex', provp))

        # Neutral conventions (\appendix, we, it, \textbf, consistent Fig.) must pass cleanly.
        neutral_tex = td / 'neutral.tex'
        neutral_tex.write_text(
            r'''\documentclass{article}\begin{document}
\section{Introduction}
We evaluate it using \textbf{strong} baselines. Fig.~\ref{fig:x} shows the flow. Fig.~\ref{fig:x} aligns with Eq.~(1).
\begin{figure}\caption{X}\label{fig:x}\end{figure}\appendix\section{Proofs}\end{document}''',
            encoding='utf-8',
        )
        assert_ok('neutral venue conventions pass tex style', audit_tex_style.validate(neutral_tex))
        assert_ok('neutral appendix passes manuscript structure', audit_manuscript_structure.validate(neutral_tex))

        # Mixed Fig. and Figure should emit a warning (not an error).
        mixed_tex = td / 'mixed.tex'
        mixed_tex.write_text(r'\documentclass{article}\begin{document}Figure 1 and Fig. 2 differ.\end{document}', encoding='utf-8')
        m_errs, m_warns = audit_tex_style.validate(mixed_tex)
        assert not m_errs and any('Mixed Figure/Fig.' in w for w in m_warns), (m_errs, m_warns)

        # Internal/report language must fail audit_tex_style.
        bad_tex = td / 'bad.tex'
        bad_tex.write_text(
            r'''\documentclass{article}\begin{document}
The notebook checkpoint reached PASS/FAIL in this report.
\end{document}''',
            encoding='utf-8',
        )
        assert_bad('tex style catches internal report prose', audit_tex_style.validate(bad_tex))

        bad_state = load_asset('research_state.template.json')
        bad_state['stages']['writing'] = 'IN_PROGRESS'
        assert_bad('state dependency', validate_research_state.validate(bad_state))

        bad_nov = load_asset('novelty_ledger.template.json')
        bad_nov['closest_work_ids'] = ['P1']
        bad_nov['collision_searches'] = [x for x in bad_nov['collision_searches'] if x['type'] != 'mathematical_equivalence']
        assert_bad('novelty collision requirement', validate_novelty_ledger.validate(bad_nov))

        bad_ass = load_asset('assumption_ledger.template.json')
        bad_ass['assumptions'][0]['stress_test'] = ''
        assert_bad('testable assumption needs stress test', validate_assumption_ledger.validate(bad_ass))

        bad_data = load_asset('data_audit.template.json')
        bad_data['datasets'][0]['leakage_audit']['selection_on_test'] = 'NOT_CHECKED'
        assert_bad('leakage unresolved', validate_data_audit.validate(bad_data))

        bad_cit = load_asset('citation_ledger.template.json')
        bad_cit['references'][0]['semantic_status'] = 'MISMATCH'
        assert_bad('semantic citation mismatch', validate_citation_ledger.validate(bad_cit))

        bad_iter = load_asset('iteration_log.template.json')
        x = bad_iter['iterations'][0]
        x['final_test_examined'] = True
        x['previous_test_demoted_to_development'] = False
        x['independent_confirmation_plan'] = 'NOT_REQUIRED'
        assert_bad('test tuning protection', validate_iteration_log.validate(bad_iter))

        bad_rf = load_asset('result_forensics.template.json')
        bad_rf['statistical_validity'] = 'FAIL'
        assert_bad('result gate consistency', validate_result_forensics.validate(bad_rf))
        assert_bad('final venue needs page limit', validate_venue_profile.validate(load_asset('venue_profile.template.json'), True))

        vp_app = load_asset('venue_profile.template.json')
        vp_app['appendix_allowed_by_venue'] = True
        vp_app['supplement_allowed_by_venue'] = True
        assert_ok('venue profile allows appendix/supplement', validate_venue_profile.validate(vp_app, False))

        nested = td / 'nested'
        (nested / 'figures').mkdir(parents=True)
        (nested / 'main.tex').write_text(
            r'\documentclass{article}\usepackage{graphicx}\begin{document}\includegraphics{figures/a.pdf}\end{document}',
            encoding='utf-8',
        )
        (nested / 'figures' / 'a.pdf').write_bytes(b'x')
        assert_ok('default multi-file package allows subfolder', audit_flat_package.validate(nested, flat=False))
        assert_bad('opt-in flat package rejects subfolder', audit_flat_package.validate(nested, flat=True))

        result = td / 'result'
        for d in ['raw_results', 'processed_results', 'statistics', 'logs', 'integrity', 'figures', 'figure_data', 'cost', 'failures', 'split_manifest']:
            (result / d).mkdir(parents=True, exist_ok=True)
            (result / d / 'evidence.txt').write_text('evidence', encoding='utf-8')
        (result / 'README_RESULTS.md').write_text('# Results\n', encoding='utf-8')
        contract = load_asset('experiment_contract.template.json')
        contract['experiment_id'] = 'EXP-SELFTEST'
        config = {'method': 'M', 'dataset_version': 'D', 'seeds': [1, 2, 3, 4, 5]}
        ch = canonical_hash(config)
        eh = canonical_hash(contract)
        dh = 'd1'
        sh = 's1'
        sci = canonical_hash({'base_config_hash': ch, 'contract_hash': eh, 'dataset_hash': dh, 'split_hash': sh})
        write_json(result / 'config.json', config)
        write_json(result / 'experiment_contract.json', contract)
        write_json(
            result / 'manifest.json',
            {
                'experiment_id': 'EXP-SELFTEST',
                'config_hash': ch,
                'contract_hash': eh,
                'scientific_hash': sci,
                'dataset_hash': dh,
                'split_hash': sh,
                'completed_runs': ['M/seed/1'],
                'failed_runs': [],
            },
        )
        write_json(result / 'environment.json', {'python': 'test'})
        write_json(result / 'hardware.json', {'device': 'test'})
        assert_ok('result directory', validate_result_package.validate(result))
        zpath = td / 'result.zip'
        with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as zf:
            for f in result.rglob('*'):
                if f.is_file():
                    zf.write(f, Path('RESULT_PACKAGE') / f.relative_to(result))
        assert_ok('result zip', validate_result_package.validate(zpath))

        # Exercise one CLI fail-closed path with malformed JSON.
        badjson = td / 'broken.json'
        badjson.write_text('{broken', encoding='utf-8')
        proc = subprocess.run([sys.executable, '-B', str(ROOT / 'validate_claim_ledger.py'), str(badjson)], capture_output=True, text=True, timeout=10)
        payload = json.loads(proc.stdout)
        assert proc.returncode != 0 and payload.get('status') == 'ERROR', payload

        # Exercise release orchestrator as a real subprocess on a valid manuscript.
        proc = subprocess.run([sys.executable, '-B', str(ROOT / 'final_release_check.py'), str(valid)], capture_output=True, text=True, timeout=30)
        payload = json.loads(proc.stdout)
        assert proc.returncode == 0 and payload.get('status') == 'PASS', payload

    print(json.dumps({'status': 'PASS', 'tests': 'all deterministic integration fixtures passed'}, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

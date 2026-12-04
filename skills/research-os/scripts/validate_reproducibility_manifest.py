#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys


def validate(data):
    errors, warnings = [], []
    req = ['project_id','code_version','environment','hardware','datasets','configs','seeds','raw_results','processed_results','figure_table_generation','known_failures','secrets_removed','personal_paths_removed','license_status']
    errors += require_keys(data, req)
    if errors:
        return errors, warnings
    for key in ['code_version','environment','datasets','configs','seeds','raw_results','processed_results','figure_table_generation','license_status']:
        if not nonempty(data.get(key)):
            errors.append(f'{key} must be non-empty.')
    if data.get('secrets_removed') is not True:
        errors.append('secrets_removed must be true before release.')
    if data.get('personal_paths_removed') is not True:
        errors.append('personal_paths_removed must be true before release.')
    if data.get('known_failures'):
        warnings.append('Known failures are preserved; ensure they are reflected in limitations/negative results where scientifically relevant.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('manifest_json')
    args = ap.parse_args()
    return finish(*validate(load_json(args.manifest_json)))


if __name__ == '__main__':
    fail_closed(main)

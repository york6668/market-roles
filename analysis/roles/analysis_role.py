#!/usr/bin/env python3
"""Local analysis-role paths and native entrypoints; never schedules a model."""
import argparse
import json
import os
from pathlib import Path
import plistlib
import subprocess
import sys

import role_support


def machine_config(path):
    value = role_support.config(path)
    if value['role'] != 'analysis':
        raise ValueError('analysis machine configuration required')
    for key in ('project_dir', 'skill_dir', 'reader_data_dir', 'reader_evidence_path'):
        role_support.local_path(value[key])
    return value


def configure_paths(value):
    if value.get('node_config'):
        os.environ['BTC_NODE_CONFIG'] = str(role_support.local_path(value['node_config']))
    project = role_support.local_path(value['project_dir'])
    skill = role_support.local_path(value['skill_dir'])
    reader = role_support.local_path(value['code_dir']) / role_support.relative_path(value['entrypoint'])
    os.environ['BTC_COLLECTOR_CONTRACT_PATH'] = str(reader.parent / 'btc_evidence.py')
    os.environ['BTC_READER_DATA_DIR'] = value['reader_data_dir']
    os.environ['BTC_READER_EVIDENCE_PATH'] = value['reader_evidence_path']
    if value.get('frozen_market_python'):
        os.environ['BTC_FROZEN_MARKET_PYTHON'] = str(role_support.local_path(value['frozen_market_python']))
    sys.path[:0] = [str(skill / 'scripts'), str(reader.parent)]
    return project, skill, reader


def check(value):
    project, skill, reader = configure_paths(value)
    result = role_support.check(value)
    root = skill.resolve().parents[1]
    contract = root / 'export-manifest.json'
    result['checks'].update({
        'strategy_entrypoint': (root / 'scripts/release.py').is_file() and (skill / 'scripts/trading_client.py').is_file(),
        'effective_decisions': (skill / 'references/effective-decisions.md').is_file(),
        'node_config': bool(value.get('node_config') and role_support.local_path(value['node_config']).is_file()),
        'live_recovery': contract.is_file() and role_support.read_json(contract).get(
            'content_contract', {}).get('recovery') == 'BTC_LIVE_RECOVERY_V2',
        'reader_contract': (reader.parent / 'btc_evidence.py').is_file(),
        'fact_files_present': all((project / n).is_file() for n in ('资产配置.md', '操作记录.md', '纠正记录.md')),
    })
    result['ready'] = all(result['checks'].values())
    result['analysis_scheduler'] = 'Codex local automation; managed separately'
    result['credentials'] = 'local Keychain btc.telegram.reader / bot_token; never exported'
    return result


def render_reader(config_path, destination):
    value = machine_config(config_path)
    minute = value.get('reader_minute')
    if type(minute) is not int or not 0 <= minute <= 59:
        raise ValueError('reader_minute must be an integer from 0 to 59 when rendering the reader')
    # The common helper owns candidate rendering. The analysis adapter only
    # preserves this existing reader's calendar schedule and local path binding.
    result = role_support.render_service(config_path, destination)
    path = Path(destination)
    candidate = plistlib.loads(path.read_bytes())
    for key in ('RunAtLoad', 'KeepAlive', 'StartInterval'):
        candidate.pop(key, None)
    candidate['StartCalendarInterval'] = {'Minute': value['reader_minute']}
    candidate['EnvironmentVariables'] = dict(value.get('environment', {}),
        BTC_READER_DATA_DIR=value['reader_data_dir'], BTC_READER_EVIDENCE_PATH=value['reader_evidence_path'])
    candidate['StandardOutPath'] = value.get('reader_stdout', candidate['StandardOutPath'])
    candidate['StandardErrorPath'] = value.get('reader_stderr', candidate['StandardErrorPath'])
    path.write_bytes(plistlib.dumps(candidate))
    return result


def link_project(value):
    project, skill, reader = configure_paths(value)
    reader_link = project / 'telegram_reader'
    reader_code = reader.parent
    links = {
        reader_link: reader_code,
        project / '策略证据.md': Path(value['reader_evidence_path']),
    }
    for link, target in links.items():
        if link == target:
            continue
        if link.is_symlink() and link.resolve() == target.resolve():
            continue
        if link.exists() or link.is_symlink():
            raise ValueError('existing project content must be reviewed before linking: ' + str(link))
    for link, target in links.items():
        if link == target or link.is_symlink():
            continue
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(target)
    return {'links': len(links), 'services_started': False}


def strategy_entry(value):
    # Resolve the same authoritative release used by the existing automation.
    config = role_support.local_path(value['node_config'])
    node = role_support.read_json(config)
    if (node.get('schema') != 'BTC_NODE_CONFIG_V1'
            or role_support.local_path(node['project_dir']).resolve() != role_support.local_path(value['project_dir']).resolve()):
        raise ValueError('select the node configuration for this project')
    current = (role_support.local_path(node['release_root']) / 'current').resolve(strict=True)
    if (current / 'skill/btc-core-strategy').resolve() != role_support.local_path(value['skill_dir']).resolve():
        raise ValueError('use the skill and native client of the same active release')
    return [str(role_support.local_path(node['python'])), str(current / 'scripts/release.py'),
            '--node-config', str(config)]


def recovery_inputs(value):
    # Status only. Recovery content and the writer lock remain on the database node.
    result = subprocess.run([*strategy_entry(value), 'data'],
                            input=json.dumps({'method': 'status', 'params': {}}),
                            text=True, capture_output=True, timeout=30)
    if result.returncode or not (answer := json.loads(result.stdout)).get('ok'):
        raise ValueError('cannot verify the original Docker writer and recovery status')
    status = answer['result']
    if status['schema'] != 2 or status['writer']['owner'] != 'DOCKER':
        raise ValueError('the current analysis database is not ready for LIVE_V2 recovery')
    return {'schema': status['schema'], 'writer': 'DOCKER', 'pending_operations': status['pending_operations'],
            'recovery': 'BTC_LIVE_RECOVERY_V2', 'contents_exported': False, 'state_config_modified': False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('check')
    sub.add_parser('link-project')
    sub.add_parser('recovery-inputs')
    p = sub.add_parser('render-reader'); p.add_argument('destination')
    for name in ('strategy', 'reader'):
        p = sub.add_parser(name); p.add_argument('arguments', nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    value = machine_config(args.config)
    if args.command == 'check':
        result = check(value)
    elif args.command == 'render-reader':
        result = render_reader(args.config, args.destination)
    elif args.command == 'link-project':
        result = link_project(value)
    elif args.command == 'recovery-inputs':
        result = recovery_inputs(value)
    else:
        project, skill, reader_path = configure_paths(value)
        tail = args.arguments[1:] if args.arguments[:1] == ['--'] else args.arguments
        if args.command == 'strategy':
            if tail != ['status'] and not (len(tail) == 3 and tail[:2] == ['trading', '--run-id']):
                raise ValueError('use status, or trading --run-id with the active native run')
            return subprocess.call([*strategy_entry(value), *tail])
        import reader
        return reader.main(tail)
    print(json.dumps(result, ensure_ascii=False))
    return 1 if args.command == 'check' and not result['ready'] else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, KeyError, OSError, subprocess.TimeoutExpired) as exc:
        print(json.dumps({'error': type(exc).__name__, 'message': str(exc)}), file=sys.stderr)
        sys.exit(1)

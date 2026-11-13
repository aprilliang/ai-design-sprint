#!/usr/bin/env python3
"""Lead-owned, atomic sprint records. This does not authenticate human decisions."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
from datetime import datetime, timezone

STAGES = ['Frame', 'Explore independently', 'Cross-critique', 'Reframe',
          'Human direction', 'Develop', 'Stress-test and refine', 'Synthesize and hand off']

def require(condition, message):
    if not condition:
        raise ValueError(message)

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def artifact(run, name):
    p = (run / name).resolve()
    require(run in p.parents and p.is_file(), 'Artifact must be an existing file inside the run')
    require(p != run / 'state.json', 'State is not an output artifact')
    return p

def save(run, state):
    # Only the lead writes state. Replace one complete document, never partial JSON.
    fd, name = tempfile.mkstemp(prefix='.state-', dir=run)
    try:
        with os.fdopen(fd, 'w') as out:
            json.dump(state, out, indent=2, ensure_ascii=False)
            out.write('\n')
            out.flush()
            os.fsync(out.fileno())
        os.replace(name, run / 'state.json')
    finally:
        if os.path.exists(name):
            os.unlink(name)

def event(state, kind, **data):
    state['events'].append(dict(id=len(state['events']) + 1, kind=kind,
                               time=datetime.now(timezone.utc).isoformat(), **data))

def init(run, roles, mode, start=0):
    source = Path(__file__).resolve().parents[1]
    repo = source.parents[1] if source.parent.name == 'skills' else source
    require(run != repo and repo not in run.parents, 'Sprint artifacts must be outside the skill repository')
    require(not run.exists(), 'Run already exists; use status to resume')
    require(roles and len(set(roles)) == len(roles) and all(re.fullmatch(r'R[1-9][0-9]*', r) for r in roles), 'Unique role IDs such as R1, R2 are required')
    require(start in (0, 2, 6), 'Entry stages: 0, 2, or 6; later entries need an existing direction in the brief')
    run.mkdir(parents=True)
    for folder in ('roles', 'rounds'):
        (run / folder).mkdir()
    state = dict(schema_version=1, stage=start, mode=mode, roles=roles, brief_version=1,
                 pending=None, complete=False, packets={}, outputs={}, decisions=[], events=[])
    event(state, 'initialized', start=start, skipped=list(range(start)))
    save(run, state)
    return state

def load(run):
    state = json.loads((run / 'state.json').read_text())
    require(state.get('schema_version') == 1, 'Unsupported state version')
    # Detect changed or lost accepted outputs before continuing a run.
    for name, sha in state['outputs'].items():
        require(digest(artifact(run, name)) == sha, f'Accepted artifact changed: {name}. Restore it; put revisions in new files.')
    return state

def validate_packet(p, state):
    require(isinstance(p, dict), 'Packet must be an object')
    require(p.get('role') in state['roles'], 'Unknown role')
    require(p.get('stage') == state['stage'], 'Wrong stage')
    require(p.get('brief_version') == state['brief_version'], 'Stale brief version')
    require(p.get('status') in ('complete', 'failed'), 'Status must be complete or failed')
    require(nonempty(p.get('summary')), 'Summary required')
    for key in ('evidence', 'assumptions', 'concerns', 'ideas', 'critiques'):
        require(isinstance(p.get(key), list), f'{key} must be a list')
    for e in p['evidence']:
        require(isinstance(e, dict) and all(nonempty(e.get(k)) for k in ('id', 'source', 'claim', 'kind')), 'Evidence needs id, source, claim, kind')
        require(e['kind'] in ('user-provided', 'observed', 'assumption', 'ai-proposed'), 'Invalid evidence kind')
    ids = []
    for idea in p['ideas']:
        require(isinstance(idea, dict) and all(nonempty(idea.get(k)) for k in ('id', 'proposal', 'rationale', 'tradeoff', 'test')), 'Incomplete idea')
        require(idea['id'].startswith(p['role'] + '-I'), 'Idea ID must identify its role')
        require(isinstance(idea.get('shortlisted'), bool), 'Shortlisted must be boolean')
        ids.append(idea['id'])
    require(len(ids) == len(set(ids)), 'Duplicate idea IDs')
    for critique in p['critiques']:
        require(isinstance(critique, dict) and all(nonempty(critique.get(k)) for k in ('idea_id', 'kind', 'reason', 'test')), 'Incomplete critique')
        require(critique['kind'] in ('build', 'challenge', 'stress-test'), 'Invalid critique kind')
    if p['status'] == 'complete' and state['stage'] == 1:
        require(bool(ids), 'Exploration needs ideas')
    if p['status'] == 'complete' and state['stage'] == 2:
        require({'build', 'challenge'} <= {c['kind'] for c in p['critiques']}, 'Cross-critique needs a build and challenge')

def change(run, state, action, **args):
    require(not state['complete'], 'Run is complete; start another run for further work')
    stage = state['stage']
    if action == 'accept':
        require(not state['pending'], 'Human decision pending')
        path = artifact(run, args['file'])
        packet = json.loads(path.read_text())
        validate_packet(packet, state)
        state['packets'].setdefault(str(stage), {})[packet['role']] = packet['status']
        state['outputs'][args['file']] = digest(path)
        event(state, 'packet', file=args['file'], role=packet['role'], status=packet['status'])
    elif action == 'checkpoint':
        require(not state['pending'], 'A checkpoint is already pending')
        require(nonempty(args['question']), 'Decision question required')
        state['pending'] = dict(stage=stage, question=args['question'])
        event(state, 'checkpoint', **state['pending'])
    elif action == 'decide':
        require(state['pending'], 'No pending checkpoint')
        require(all(nonempty(args.get(k)) for k in ('response', 'source')), 'Actual human response and message source required')
        decision = dict(stage=stage, question=state['pending']['question'], response=args['response'], source=args['source'], next_stage=args['next_stage'])
        state['decisions'].append(decision)
        event(state, 'human-direction-recorded', **decision)
        state['pending'] = None
        state['stage'] = args['next_stage']
        # A new direction invalidates current packets, but retains history and files.
        state['brief_version'] += 1
        state['packets'] = {}
    elif action == 'finish':
        require(not state['pending'], 'Human decision pending')
        require(stage != 4, 'Stage 4 requires checkpoint then decide')
        if stage in (0, 1, 2, 6):
            batch = state['packets'].get(str(stage), {})
            require(all(batch.get(r) == 'complete' for r in state['roles']), 'Missing or failed contributions: retry or ask human to revise the run')
        path = artifact(run, args['summary'])
        summary = path.read_text()
        require(nonempty(summary), 'Stage summary must not be empty')
        require(len(summary.split()) <= 250, 'Stage summary must be at most 250 words')
        state['outputs'][args['summary']] = digest(path)
        event(state, 'stage-completed', stage=stage, summary=args['summary'])
        if stage == 7:
            state['complete'] = True
        else:
            state['stage'] += 1
    save(run, state)
    return state

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', required=True, type=lambda s: Path(s).expanduser().resolve())
    sub = parser.add_subparsers(dest='action', required=True)
    p = sub.add_parser('init')
    p.add_argument('--roles', nargs='+', required=True)
    p.add_argument('--mode', choices=['claude-native', 'codex-native', 'simulation', 'manual'], required=True)
    p.add_argument('--start', type=int, choices=[0, 2, 6], default=0)
    sub.add_parser('status')
    p = sub.add_parser('accept'); p.add_argument('--file', required=True)
    p = sub.add_parser('finish'); p.add_argument('--summary', required=True)
    p = sub.add_parser('checkpoint'); p.add_argument('--question', required=True)
    p = sub.add_parser('decide')
    p.add_argument('--response', required=True); p.add_argument('--source', required=True)
    p.add_argument('--next-stage', type=int, choices=range(8), required=True)
    args = vars(parser.parse_args())
    run, action = args.pop('run'), args.pop('action')
    try:
        state = init(run, **args) if action == 'init' else load(run)
        if action not in ('init', 'status'):
            state = change(run, state, action, **args)
        print(json.dumps(state, indent=2, ensure_ascii=False))
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(1, f'{error}\n')

if __name__ == '__main__':
    main()

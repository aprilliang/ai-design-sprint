import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]

def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

sprint = module('sprint', ROOT / 'skills/ai-design-sprint/scripts/sprint.py')
installer = module('installer', ROOT / 'scripts/install.py')

class Workflow(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.run = Path(self.temp.name).resolve() / 'run'
        self.state = sprint.init(self.run, ['R1', 'R2'], 'codex-native')

    def packet(self, role, status='complete'):
        stage = self.state['stage']
        p = dict(role=role, stage=stage, brief_version=self.state['brief_version'],
                 status=status, summary='A useful finding', evidence=[], assumptions=[],
                 concerns=[], ideas=[], critiques=[])
        if stage == 1:
            p['ideas'] = [dict(id=role+'-I1', proposal='A concept', rationale='Assumption', tradeoff='Cost', test='Observe use', shortlisted=True)]
        if stage == 2:
            p['critiques'] = [dict(idea_id='R2-I1' if role == 'R1' else 'R1-I1', kind=k, reason='Scenario', test='Try it') for k in ('build','challenge')]
        name = f'{stage}-{role}-{status}-{len(self.state["events"])}.json'
        (self.run / name).write_text(json.dumps(p))
        sprint.change(self.run, self.state, 'accept', file=name)
        return name

    def finish(self):
        name = f'{self.state["stage"]}-summary.md'
        (self.run/name).write_text('Findings. Uncertainty. Next action.')
        return sprint.change(self.run, self.state, 'finish', summary=name)

    def test_full_flow_and_resume(self):
        for stage in range(4):
            if stage in (0,1,2):
                for role in self.state['roles']: self.packet(role)
            self.finish()
            self.state = sprint.load(self.run)
        with self.assertRaisesRegex(ValueError, 'checkpoint'):
            self.finish()
        sprint.change(self.run, self.state, 'checkpoint', question='Choose a direction')
        self.state = sprint.load(self.run)
        with self.assertRaisesRegex(ValueError, 'pending'):
            self.finish()
        sprint.change(self.run, self.state, 'decide', response='TEST FIXTURE: develop R1-I1', source='synthetic test input; not a real user', next_stage=5)
        self.assertEqual(self.state['brief_version'], 2)
        self.finish()
        for role in self.state['roles']: self.packet(role)
        self.finish(); self.finish()
        self.assertTrue(sprint.load(self.run)['complete'])
        with self.assertRaisesRegex(ValueError, 'complete'):
            self.finish()

    def test_missing_and_failed_roles_block(self):
        self.packet('R1')
        with self.assertRaisesRegex(ValueError, 'Missing'):
            self.finish()
        self.packet('R2','failed')
        with self.assertRaisesRegex(ValueError, 'failed'):
            self.finish()
        self.packet('R2'); self.finish()

    def test_tampering_and_missing_files(self):
        name = self.packet('R1')
        path = self.run/name
        content=path.read_text(); path.write_text('{}')
        with self.assertRaisesRegex(ValueError, 'changed'):
            sprint.load(self.run)
        path.write_text(content); sprint.load(self.run)
        path.unlink()
        with self.assertRaises(ValueError): sprint.load(self.run)

    def test_path_escape(self):
        outside=Path(self.temp.name)/'outside.json'; outside.write_text('{}')
        with self.assertRaises(ValueError):
            sprint.change(self.run, self.state, 'accept', file='../outside.json')
        (self.run/'link.json').symlink_to(outside)
        with self.assertRaises(ValueError):
            sprint.change(self.run, self.state, 'accept', file='link.json')

    def test_pending_blocks_accept_and_requires_source(self):
        sprint.change(self.run, self.state, 'checkpoint', question='Resolve scope')
        with self.assertRaisesRegex(ValueError, 'pending'): self.packet('R1')
        with self.assertRaises(ValueError):
            sprint.change(self.run, self.state, 'decide', response='Pick A', source='', next_stage=1)
        self.assertIsNotNone(sprint.load(self.run)['pending'])

    def test_stale_output_and_invalid_contract(self):
        p=dict(role='R1',stage=0,brief_version=0,status='complete',summary='hi',evidence=[],assumptions=[],concerns=[],ideas=[],critiques=[])
        with self.assertRaisesRegex(ValueError,'Stale'): sprint.validate_packet(p,self.state)
        p['brief_version']=1; p['evidence']=[dict(id='E1')]
        with self.assertRaisesRegex(ValueError,'Evidence'): sprint.validate_packet(p,self.state)

    def test_ai_proposal_provenance(self):
        p=dict(role='R1',stage=0,brief_version=1,status='complete',summary='Role concern',
               evidence=[dict(id='P1',source='roles/R1.md',claim='Lead-proposed role',kind='ai-proposed')],
               assumptions=[],concerns=[],ideas=[],critiques=[])
        sprint.validate_packet(p,self.state)
        p['evidence'][0]['kind']='verified-by-consensus'
        with self.assertRaisesRegex(ValueError,'Invalid evidence'):
            sprint.validate_packet(p,self.state)

    def test_refinement_and_no_overwrite(self):
        with self.assertRaises(ValueError): sprint.init(self.run,['R1'],'codex-native')
        run2=Path(self.temp.name)/'refine'
        s=sprint.init(run2,['R1'],'claude-native',6)
        self.assertEqual(s['events'][0]['skipped'],list(range(6)))
        with self.assertRaises(ValueError):
            sprint.init(ROOT/'sprint-should-not-exist',['R1'],'codex-native')

    def test_interrupted_save_preserves_prior_state(self):
        before=(self.run/'state.json').read_bytes()
        self.assertTrue((self.run/'roles').is_dir())
        self.assertTrue((self.run/'rounds').is_dir())
        with patch.object(sprint.os, 'replace', side_effect=OSError('interrupted')):
            with self.assertRaises(OSError):
                sprint.change(self.run,self.state,'checkpoint',question='Choose')
        self.assertEqual((self.run/'state.json').read_bytes(),before)
        self.assertIsNone(sprint.load(self.run)['pending'])

    def test_empty_summary_does_not_advance(self):
        for role in self.state['roles']: self.packet(role)
        (self.run/'empty.md').write_text('  \n')
        with self.assertRaisesRegex(ValueError, 'must not be empty'):
            sprint.change(self.run, self.state, 'finish', summary='empty.md')
        self.assertEqual(sprint.load(self.run)['stage'], 0)

    def test_fallback_modes_are_explicit_and_keep_checkpoint(self):
        for mode in ('manual', 'simulation'):
            run=Path(self.temp.name)/mode
            state=sprint.init(run,['R1'],mode,6)
            sprint.change(run,state,'checkpoint',question='Change a protected constraint?')
            restored=sprint.load(run)
            self.assertEqual(restored['mode'],mode)
            self.assertEqual(restored['pending']['stage'],6)
            (run/'summary.md').write_text('Do not bypass the pending decision.')
            with self.assertRaisesRegex(ValueError,'pending'):
                sprint.change(run,restored,'finish',summary='summary.md')

    def test_personal_installs_in_clean_home(self):
        home=Path(self.temp.name)/'clean-home'
        with patch.object(installer.Path,'home',return_value=home):
            for host in ('claude','codex'):
                dest=installer.install(host)
                source=ROOT/'skills/ai-design-sprint'
                for item in source.rglob('*'):
                    if item.is_file() and item.suffix != '.pyc' and item.name != '.DS_Store':
                        self.assertEqual(item.read_bytes(),(dest/item.relative_to(source)).read_bytes())
                self.assertFalse((dest/'.DS_Store').exists())

    def test_claude_personal_skill_warning(self):
        home=Path(self.temp.name)/'home'
        personal=home/'.claude/skills/ai-design-sprint/SKILL.md'
        personal.parent.mkdir(parents=True); personal.write_text('old skill')
        with patch.object(installer.Path,'home',return_value=home):
            self.assertIn('priority',installer.shadow_warning('claude',self.temp.name))
            self.assertIsNone(installer.shadow_warning('codex',self.temp.name))
            self.assertIsNone(installer.shadow_warning('claude',None))
        self.assertEqual(personal.read_text(),'old skill')

    def test_both_installers_preserve_existing(self):
        for host,folder in [('claude','.claude'),('codex','.agents')]:
            dest=installer.install(host,self.temp.name)
            self.assertEqual(dest,Path(self.temp.name).resolve()/folder/'skills/ai-design-sprint')
            self.assertTrue((dest/'references/native-hosts.md').is_file())
            self.assertTrue((dest/'scripts/sprint.py').is_file())
            (dest/'sentinel').write_text('preserve')
            with self.assertRaises(ValueError): installer.install(host,self.temp.name)
            self.assertEqual((dest/'sentinel').read_text(),'preserve')

if __name__ == '__main__': unittest.main()

"""Physical refusal protocol only; no Java method or dispatch credit."""
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'


class JavaInfrastructureFailureTests(unittest.TestCase):
    def test_refusal_is_distinct_and_propagates_without_source_catch_or_later_effects(self):
        runtime = PROJECT / 'src/runtime/JavaInfrastructureFailure.gd'
        proof = PROJECT / 'tools/runtime_proofs/JavaInfrastructureFailureProof.gd'
        self.assertTrue(runtime.is_file(), 'separate infrastructure refusal carrier missing')
        self.assertTrue(proof.is_file(), 'refusal propagation proof missing')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'actual Godot required; do not skip')
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(('127.0.0.1', 7777)), 0,
                                'TCP 7777 is owned; defer launch')
        with tempfile.TemporaryDirectory(prefix='java-refusal-') as temporary:
            target = Path(temporary)
            for relative in ['src/runtime/JavaCompletion.gd',
                             'src/runtime/JavaInfrastructureFailure.gd',
                             'tools/runtime_proofs/JavaInfrastructureFailureProof.gd']:
                destination = target / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(PROJECT / relative, destination)
            (target / 'project.godot').write_text(
                'config_version=5\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n',
                encoding='utf8')
            result = subprocess.run([engine, '--headless', '--path', str(target),
                                     '--script', 'tools/runtime_proofs/JavaInfrastructureFailureProof.gd'],
                                    capture_output=True, text=True, encoding='utf8', timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn('ERROR:', result.stdout + result.stderr)
        print(result.stdout, end='')
        payloads = [json.loads(line.split(' ', 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith('JAVA_INFRASTRUCTURE_FAILURE ')]
        self.assertEqual(len(payloads), 1, result.stdout + result.stderr)
        self.assertEqual(payloads[0]['version'], '4.6.2.stable.official.71f334935')
        self.assertEqual(set(payloads[0]['matches']), {
            'exact_carrier', 'diagnostic_fields', 'not_completion', 'three_completion_kinds',
            'normal_defaults_distinct', 'source_throw_distinct', 'same_refusal_two_frames',
            'right_getter_suppressed', 'trailing_effects_suppressed', 'source_catch_suppressed',
            'prior_effects_preserved', 'normal_path_continues', 'source_throw_same_identity',
            'source_throw_uses_source_catch', 'independent_refusals'})
        self.assertTrue(all(value is True for value in payloads[0]['matches'].values()), payloads)


if __name__ == '__main__':
    unittest.main()

"""Actual native admission; visible MCP acceptance remains a separate gate."""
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


class LVarValueDispatchTests(unittest.TestCase):
    def test_native_closed_admission_precedes_getter_effects(self):
        self.run_native(False)

    def test_native_crlf_checkout_preserves_admission_and_results(self):
        self.run_native(True)

    def run_native(self, crlf):
        dispatch = PROJECT / 'src/runtime/LVarValueDispatch.gd'
        proof = PROJECT / 'tools/runtime_proofs/LVarValueDispatchProof.gd'
        self.assertTrue(dispatch.is_file(), 'closed invocation boundary missing')
        self.assertTrue(proof.is_file(), 'actual admission proof missing')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'actual Godot required; no skip')
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(('127.0.0.1', 7777)), 0, 'TCP 7777 owned')
        with tempfile.TemporaryDirectory(prefix='lvar-value-dispatch-') as temporary:
            target = Path(temporary)
            shutil.copytree(PROJECT / 'src/runtime', target / 'src/runtime')
            for relative in ['src/generated/classes/mindustry/logic/LVar.gd',
                             'src/generated/value_dispatch/LVarValueCohort.gd',
                             'tools/runtime_proofs/LVarValueDispatchProof.gd']:
                destination = target / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(PROJECT / relative, destination)
            (target / 'project.godot').write_text('config_version=5\n', encoding='utf8')
            if crlf:
                for script in target.rglob('*.gd'):
                    script.write_bytes(script.read_bytes().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n'))
            result = subprocess.run([engine, '--headless', '--path', str(target), '--script',
                                     'tools/runtime_proofs/LVarValueDispatchProof.gd'],
                                    capture_output=True, text=True, encoding='utf8', timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn('ERROR:', result.stdout + result.stderr)
        print(result.stdout, end='')
        payloads = [json.loads(line.split(' ', 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith('LVAR_VALUE_DISPATCH ')]
        self.assertEqual(len(payloads), 1)
        self.assertEqual(payloads[0]['version'], '4.6.2.stable.official.71f334935')
        self.assertEqual(set(payloads[0]['matches']), {
            'base_object_identity', 'base_numeric_object_null', 'base_num_double',
            'base_num_nan_zero', 'base_num_infinity_zero', 'base_object_num_truth',
            'null_is_source_npe', 'unknown_script_refused', 'legacy_child_refused',
            'unknown_grandchild_refused', 'no_legacy_effects', 'no_canonical_effects',
            'no_marker_admission', 'wrong_descriptor_refused', 'primitive_result_refused',
            'void_result_refused', 'wrong_double_payload_refused', 'fake_throw_refused',
            'real_throw_preserved', 'infrastructure_preserved', 'wrong_object_payload_refused'})
        self.assertTrue(all(flag is True for flag in payloads[0]['matches'].values()), payloads)


if __name__ == '__main__':
    unittest.main()

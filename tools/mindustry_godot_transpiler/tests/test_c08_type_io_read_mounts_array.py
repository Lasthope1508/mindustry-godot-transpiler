import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadMountsArrayProof.gd'

PROOF_KEYS = ['mounts_updates_aim', 'mounts_state_bits_set_flags', 'mounts_extra_entries_ignored', 'mounts_empty_is_empty', 'mounts_returns_one_key_envelope', 'mounts_result_has_mounts_key', 'mounts_deterministic', 'mounts_stateless_across_calls']

EXPECTED_EXPRS = ['    public static WeaponMount[] readMounts(Reads read, WeaponMount[] mounts){', '        byte len = read.b();', '            byte state = read.b();', '            float ax = read.f(), ay = read.f();', '            if(i <= mounts.length - 1){', '                WeaponMount m = mounts[i];', '                m.aimX = ax;', '                m.aimY = ay;', '                m.shoot = (state & 1) != 0;', '                m.rotate = (state & 2) != 0;', '        return mounts;', 'public class TypeIO{']


class C08TypeIoReadMountsArrayTests(unittest.TestCase):
    def test_c08_type_io_read_mounts_array_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readMounts(Reads, WeaponMount[])
        # (TypeIO.java:288-304) is one of the six
        # bundled TypeIO plan/mount decodes of N2654
        # (batch C8-35 SLOT-B3, Tier B). Frame: the GD
        # function receives the already-read byte length,
        # the precomputed mount array and the already-read
        # per-entry (state, aimX, aimY) values -- there is
        # no stream in GD. Only entries whose index fits
        # the array update a mount (the Java `i <=
        # mounts.length - 1` guard); extra entries are
        # consumed by the frame and ignored.
        self.assertIn(
            'TypeIO.readMounts(Reads, WeaponMount[])',
            ledger['N2654']['java_method'],
        )
        for symbol_name in ['source_type_io_read_mounts_array_state_input.length', 'source_type_io_read_mounts_array_state_input.mounts', 'source_type_io_read_mounts_array_state_input.entries', 'source_type_io_read_mounts_array_state_result.mounts']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2654']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_mounts_array_state',
            ledger['N2654']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadMountsArrayProof',
            ledger['N2654']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_mounts_array_registration', 'test_all_c08_type_io_read_mounts_array_input_evidence_is_exact', 'test_type_io_read_mounts_array_state', 'test_reference_graph_and_actual_c08_type_io_read_mounts_array']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2654']['tests'])
        for symbol_name in ['source_type_io_read_mounts_array_state_input.length', 'source_type_io_read_mounts_array_state_input.mounts', 'source_type_io_read_mounts_array_state_input.entries', 'source_type_io_read_mounts_array_state_result.mounts']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_mounts_array_state'))
        self.assertTrue(ledger['N2654']['deferred_exprs'])

    def test_all_c08_type_io_read_mounts_array_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_mounts_array_state_input.length', 'source_type_io_read_mounts_array_state_input.mounts', 'source_type_io_read_mounts_array_state_input.entries', 'source_type_io_read_mounts_array_state_result.mounts']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_mounts_array_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2654']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_mounts_array_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readMounts(Reads, WeaponMount[])
        # (TypeIO.java:288-304): the GD function follows
        # the frame of the C8-30 SLOT-B3 draft:
        # precomputed length + mounts + entries in,
        # mounts envelope out. Function order in the GD
        # file follows the Java order (288 readMounts
        # array -> 309 readMounts -> 315 readAbilities
        # array); this is the first function in the file.
        self.assertIn('static func source_type_io_read_mounts_array_state(length: int, mounts: Array, entries: Array) -> Dictionary:', type_io_state)
        self.assertIn('result[i]["shoot"] = (int(entry.get("state")) & 1) != 0', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_mounts_array_state'), type_io_state.index('static func source_type_io_read_mounts_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_mounts_state'), type_io_state.index('static func source_type_io_read_abilities_array_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_mounts_array(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadMountsArrayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_MOUNTS_ARRAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

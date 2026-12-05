import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAPS_STATE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
SHUFFLE_MODE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsGetShuffleModeProof.gd'

PROOF_KEYS = [
    'shuffle_mode_none_returns_shuffle_mode_none',
    'shuffle_mode_all_returns_shuffle_mode_all',
    'shuffle_mode_custom_returns_shuffle_mode_custom',
    'shuffle_mode_builtin_returns_shuffle_mode_builtin',
    'shuffle_mode_returns_one_key_envelope',
    'shuffle_mode_returns_string',
    'shuffle_mode_deterministic',
    'shuffle_mode_result_has_shuffle_mode_key',
]


class C08MapsGetShuffleModeTests(unittest.TestCase):
    def test_c08_maps_get_shuffle_mode_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Maps.getShuffleMode() (Maps.java:55-57) is
        # C8-22 SLOT-C, the maps-cluster opener
        # (draft C8-22 §3, C8-19 §8): a single pure
        # accessor -- `return shuffleMode;` -- on
        # the field `private ShuffleMode shuffleMode
        # = ShuffleMode.all;` (Maps.java:48).
        # ShuffleMode is an inner enum of Maps
        # (Maps.java:493-497) with 4 values in
        # order: none, all, custom, builtin -- each
        # carries a live MapProvider lambda, which
        # is NOT ported; only this field accessor
        # is. The frame passes the precomputed enum
        # name as a String, and the GD function
        # returns "ShuffleMode." + name (the
        # ContentType precedent of N2493/N2581/
        # N2582: GD returns the simple enum name,
        # not the fully-qualified inner-enum name
        # "Maps.ShuffleMode.all" -- main-thread
        # decision at number assignment).
        self.assertEqual(
            ledger['N2588']['java_method'],
            'Maps.getShuffleMode()',
        )
        self.assertEqual(
            ledger['N2588']['source_symbols'],
            [
                'source_maps_get_shuffle_mode_state_input.shuffle_mode',
                'source_maps_get_shuffle_mode_state_result.shuffle_mode',
            ],
        )
        for name in ledger['N2588']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_get_shuffle_mode_state'))
        self.assertEqual(ledger['N2588']['runtime_proof'], '/root/C08MapsGetShuffleModeProof')
        self.assertEqual(
            ledger['N2588']['tests'],
            [
                'test_c08_maps_get_shuffle_mode_registration',
                'test_all_c08_maps_get_shuffle_mode_input_evidence_is_exact',
                'test_maps_get_shuffle_mode_state',
                'test_reference_graph_and_actual_c08_maps_get_shuffle_mode',
            ],
        )
        self.assertTrue(ledger['N2588']['deferred_exprs'])

    def test_all_c08_maps_get_shuffle_mode_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2588']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_get_shuffle_mode_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in ledger['N2588']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_maps_get_shuffle_mode_state(self):
        maps_state = MAPS_STATE.read_text(encoding='utf-8')
        # Maps.getShuffleMode() (Maps.java:55-57):
        # a single pure accessor -- `return
        # shuffleMode;` -- with the enum name as a
        # precomputed String input. This is the
        # FIRST function in the new GD home
        # SourceMapsState.gd (the maps cluster
        # opener); later Map/Maps slices append
        # after it in Java order.
        self.assertIn('static func source_maps_get_shuffle_mode_state(shuffle_mode: String) -> Dictionary:', maps_state)
        self.assertIn('return {"shuffle_mode": "ShuffleMode." + shuffle_mode}', maps_state)
        proof = SHUFFLE_MODE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_get_shuffle_mode(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsGetShuffleModeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_GET_SHUFFLE_MODE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

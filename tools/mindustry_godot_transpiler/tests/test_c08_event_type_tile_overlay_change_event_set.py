import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08EventTypeTileOverlayChangeEventSetProof.gd'

PROOF_KEYS = ['fields_stored', 'event_identity', 'returns_this', 'other_field_kept', 'nulls_stored', 'key_count', 'overwrite', 'event_size_kept']

EXPECTED_EXPRS = ['public class EventType{', '    public static class TileOverlayChangeEvent{', '        public TileOverlayChangeEvent set(Tile tile, Floor previous, Floor overlay){', '            this.tile = tile;', '            this.previous = previous;', '            this.overlay = overlay;', '            return this;']

INPUT_SYMBOLS = ['source_event_type_tile_overlay_change_event_set_input.tile', 'source_event_type_tile_overlay_change_event_set_input.previous', 'source_event_type_tile_overlay_change_event_set_input.overlay', 'source_event_type_tile_overlay_change_event_set_input.event', 'source_event_type_tile_overlay_change_event_set_result.event', 'source_event_type_tile_overlay_change_event_set_result.tile', 'source_event_type_tile_overlay_change_event_set_result.previous', 'source_event_type_tile_overlay_change_event_set_result.overlay']


class C08EventTypeTileOverlayChangeEventSetTests(unittest.TestCase):
    def test_c08_event_type_tile_overlay_change_event_set_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor)', ledger['N2699']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2699']['source_symbols'])
        self.assertIn('SourceGameState.source_event_type_tile_overlay_change_event_set_state', ledger['N2699']['godot_owner'])
        self.assertIn('/root/C08EventTypeTileOverlayChangeEventSetProof', ledger['N2699']['runtime_proof'])
        for name in ['test_c08_event_type_tile_overlay_change_event_set_registration', 'test_all_c08_event_type_tile_overlay_change_event_set_input_evidence_is_exact', 'test_event_type_tile_overlay_change_event_set_state', 'test_reference_graph_and_actual_c08_event_type_tile_overlay_change_event_set']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2699']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_event_type_tile_overlay_change_event_set_state'))
        self.assertTrue(ledger['N2699']['deferred_exprs'])

    def test_all_c08_event_type_tile_overlay_change_event_set_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_event_type_tile_overlay_change_event_set_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/EventType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2699']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_event_type_tile_overlay_change_event_set_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_event_type_tile_overlay_change_event_set_state(tile: Variant, previous: Variant, overlay: Variant, event: Dictionary) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_event_type_tile_floor_change_event_set_state('), state_text.index('static func source_event_type_tile_overlay_change_event_set_state('))
        self.assertLess(state_text.index('static func source_event_type_tile_overlay_change_event_set_state('), state_text.index('static func source_event_type_build_team_change_event_set_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_event_type_tile_overlay_change_event_set_state(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08EventTypeTileOverlayChangeEventSetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_EVENT_TYPE_TILE_OVERLAY_CHANGE_EVENT_SET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

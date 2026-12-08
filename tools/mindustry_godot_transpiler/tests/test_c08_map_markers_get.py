import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapMarkersGetProof.gd'

PROOF_KEYS = ['map_markers_get_present', 'map_markers_get_absent', 'map_markers_get_present_name', 'map_markers_get_ignores_marker_when_absent', 'map_markers_get_is_variant', 'map_markers_get_idempotent', 'map_markers_get_result_has_key', 'map_markers_get_result_size_one']

EXPECTED_EXPRS = ['    public @Nullable ObjectiveMarker get(int id){', '        return map.get(id);', 'public class MapMarkers implements Iterable<ObjectiveMarker>{']

INPUT_SYMBOLS = ['source_map_markers_get_input.marker_present', 'source_map_markers_get_input.marker', 'source_map_markers_get_result.marker']


class C08MapMarkersGetTests(unittest.TestCase):
    def test_c08_map_markers_get_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapMarkers.get(int) (core/src/mindustry/game/MapMarkers.java) is one of the fourteen
        # bundled methods of N2634 (batch C8-31,
        # C8-29 SLOT-A16, Tier A,
        # draft section 1 -- the whole game enum/marker singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2634 ports Difficulty.localized(), Difficulty.percentStat(float), Difficulty.percentStatNeg(float), Gamemode.valid(Map), Gamemode.description(), Gamemode.toString(), MapMarkers.get(int), MapMarkers.has(int), MapMarkers.size(), MapObjectives.get(int), MapObjectives.any(), AttackIndicators.list(), SectorInfo.getExport(Item), SectorInfo.getImportRate(Planet, Item)):
        #         public @Nullable ObjectiveMarker get(int id){
        #                 return map.get(id);
        # The N2634 ledger entry is shared by all fourteen bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633).
        self.assertIn(
            'MapMarkers.get(int)',
            ledger['N2634']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2634']['source_symbols'])
        self.assertIn(
            'SourceMapObjectivesState.source_map_markers_get_state',
            ledger['N2634']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapMarkersGetProof',
            ledger['N2634']['runtime_proof'],
        )
        for name in ['test_c08_map_markers_get_registration', 'test_all_c08_map_markers_get_input_evidence_is_exact', 'test_map_markers_get_state', 'test_reference_graph_and_actual_c08_map_markers_get']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2634']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_markers_get_state'))
        self.assertTrue(ledger['N2634']['deferred_exprs'])

    def test_all_c08_map_markers_get_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_markers_get_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapMarkers.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2634']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_markers_get_state(self):
        state = STATE_FILE.read_text(encoding='utf-8')
        # MapMarkers.get(int) (core/src/mindustry/game/MapMarkers.java)
        # Frame: The frame hands marker_present plus the marker value; null when absent.
        for line in [
'static func source_map_markers_get_state(marker_present: bool, marker: Variant) -> Dictionary:',
'\treturn {"marker": marker if marker_present else null}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_map_markers_get_state("),
            state.index("static func source_map_markers_has_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_markers_get(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapMarkersGetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_MARKERS_GET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

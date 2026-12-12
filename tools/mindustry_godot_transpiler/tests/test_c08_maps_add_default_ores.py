import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsAddDefaultOresProof.gd'

PROOF_KEYS = ['overlay_default_added', 'non_overlay_skipped', 'overlay_non_default_skipped', 'order_preserved', 'existing_filters_kept_first', 'ore_filter_defaults', 'threshold_scale_from_block', 'input_not_mutated']

EXPECTED_EXPRS = ['    public void addDefaultOres(Seq<GenerateFilter> filters){', '        Seq<Block> ores = content.blocks().select(b -> b.isOverlay() && b.asFloor().oreDefault);', '        for(Block block : ores){', '            OreFilter filter = new OreFilter();', '            filter.threshold = block.asFloor().oreThreshold;', '            filter.scl = block.asFloor().oreScale;', '            filter.ore = block;', '            filters.add(filter);', 'public class Maps{', '    public float scl = 23, threshold = 0.81f, octaves = 2f, falloff = 0.3f, tilt = 0f;', '    public Block ore = Blocks.oreCopper, target = Blocks.air;', 'public class OreFilter extends GenerateFilter{']

INPUT_SYMBOLS = ['source_maps_add_default_ores_input.blocks', 'source_maps_add_default_ores_input.filters', 'source_maps_add_default_ores_result.filters']


class C08MapsAddDefaultOresTests(unittest.TestCase):
    def test_c08_maps_add_default_ores_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.addDefaultOres(Seq<GenerateFilter>)', ledger['N2719']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2719']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_add_default_ores_state', ledger['N2719']['godot_owner'])
        self.assertIn('/root/C08MapsAddDefaultOresProof', ledger['N2719']['runtime_proof'])
        for name in ['test_c08_maps_add_default_ores_registration', 'test_all_c08_maps_add_default_ores_input_evidence_is_exact', 'test_maps_add_default_ores_state', 'test_reference_graph_and_actual_c08_maps_add_default_ores']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2719']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_add_default_ores_state'))
        self.assertTrue(ledger['N2719']['deferred_exprs'])

    def test_all_c08_maps_add_default_ores_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_add_default_ores_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2719']['exact_exprs'], expr)

    def test_maps_add_default_ores_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_maps_by_name_state('), state_text.index('static func source_maps_add_default_ores_state('))
        self.assertLess(state_text.index('static func source_maps_add_default_ores_state('), state_text.index('static func source_maps_shuffle_mode_valid_state('))
        self.assertIn('static func source_maps_add_default_ores_state(blocks: Array, filters: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_add_default_ores(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsAddDefaultOresProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_ADD_DEFAULT_ORES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

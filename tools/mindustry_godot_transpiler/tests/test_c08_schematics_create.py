import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsCreateProof.gd'

PROOF_KEYS = ['schematics_create_headless_team_null', 'schematics_create_not_found_1x1', 'schematics_create_bounds_even_odd', 'schematics_create_undiscovered_skipped', 'schematics_create_core_invisible_included', 'schematics_create_counted_dedupe', 'schematics_create_construct_current_config', 'schematics_create_keys']

EXPECTED_EXPRS = ['    public Schematic create(int x, int y, int x2, int y2){', '        Team team = headless ? null : Vars.player.team();', '        NormalizeResult result = Placement.normalizeArea(x, y, x2, y2, 0, false, maxSchematicSize);', '                if(linked != null && (!linked.isDiscovered(team) || !linked.wasVisible)) continue;', '                if(linked != null && realBlock != null && (realBlock.isVisible() || realBlock instanceof CoreBlock)){', '                    int bot = realBlock.size % 2 == 1 ? -realBlock.size/2 : -(realBlock.size - 1)/2;', '            return new Schematic(new Seq<>(), new StringMap(), 1, 1);', '        int width = x2 - x + 1, height = y2 - y + 1;', '                if(tile != null && !counted.contains(tile.pos()) && realBlock != null', '                    Object config = tile instanceof ConstructBuild cons ? cons.lastConfig : tile.config();', '                    tiles.add(new Stile(realBlock, tile.tileX() + offsetX, tile.tileY() + offsetY, config, (byte)tile.rotation));', '        return new Schematic(tiles, new StringMap(), width, height);']

INPUT_SYMBOLS = ['source_schematics_create_state_input.x', 'source_schematics_create_state_input.y', 'source_schematics_create_state_input.x2', 'source_schematics_create_state_input.y2', 'source_schematics_create_state_input.headless', 'source_schematics_create_state_input.player_team', 'source_schematics_create_state_input.normalized', 'source_schematics_create_state_input.max_schematic_size', 'source_schematics_create_state_input.cells', 'source_schematics_create_state_result.schematic', 'source_schematics_create_state_result.ops', 'source_schematics_create_state_result.found', 'source_schematics_create_state_result.team', 'source_schematics_create_state_result.bounds']


class C08SchematicsCreateTests(unittest.TestCase):
    def test_c08_schematics_create_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.create(int, int, int, int)', ledger['N2826']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2826']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_create_state', ledger['N2826']['godot_owner'])
        self.assertIn('/root/C08SchematicsCreateProof', ledger['N2826']['runtime_proof'])
        for name in ['test_c08_schematics_create_registration', 'test_all_c08_schematics_create_input_evidence_is_exact', 'test_schematics_create_state', 'test_reference_graph_and_actual_c08_schematics_create']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2826']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_create_state'))
        self.assertTrue(ledger['N2826']['deferred_exprs'])

    def test_all_c08_schematics_create_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_create_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2826']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_create_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_create_state(x: int, y: int, x2: int, y2: int, headless: bool, player_team: Variant, normalized: Dictionary, max_schematic_size: int, cells: Array) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_schematics_create_state("),
            state.index("static func source_schematics_place_launch_loadout_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_create(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsCreateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_CREATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

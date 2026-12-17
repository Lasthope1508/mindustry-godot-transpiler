import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldSetSectorRulesProof.gd'

PROOF_KEYS = ['map_name_branches', 'darkness_skip', 'content_collect_rules', 'resources_sort_dedupe', 'limit_area_restore', 'planet_fields_apply_save', 'ops_order', 'save_info_branch']

EXPECTED_EXPRS = ['    private void setSectorRules(Sector sector, boolean saveInfo){', '        state.map = new Map(StringMap.of("name", sector.preset == null ? sector.planet.localizedName + "; Sector " + sector.id : sector.preset.localizedName));', '        sector.planet.generator.addWeather(sector, state.rules);', '        ObjectSet<UnlockableContent> content = new ObjectSet<>();', '        boolean border = state.rules.limitMapArea;', '        state.rules.limitMapArea = false;', '            if(getDarkness(tile.x, tile.y) >= 3){', '            Liquid liquid = tile.floor().liquidDrop;', '            if(tile.floor().itemDrop != null && tile.block().isStatic()) content.add(tile.floor().itemDrop);', '            if(tile.overlay().itemDrop != null && tile.block().isStatic()) content.add(tile.overlay().itemDrop);', '            if(tile.wallDrop() != null) content.add(tile.wallDrop());', '            if(liquid != null && tile.block().isStatic()) content.add(liquid);', '        state.rules.limitMapArea = border;', '        state.rules.cloudColor = sector.planet.landCloudColor;', '        state.rules.planet = sector.planet;', '        sector.planet.applyRules(state.rules, !saveInfo);', '        sector.info.resources = content.toSeq();', '        sector.info.resources.sort(Structs.comps(Structs.comparing(Content::getContentType), Structs.comparingInt(c -> c.id)));', '            sector.saveInfo();']

INPUT_SYMBOLS = ['source_world_set_sector_rules_state_input.sector', 'source_world_set_sector_rules_state_input.save_info', 'source_world_set_sector_rules_state_input.tiles', 'source_world_set_sector_rules_state_input.limit_map_area', 'source_world_set_sector_rules_state_result.ops', 'source_world_set_sector_rules_state_result.map_name', 'source_world_set_sector_rules_state_result.resources', 'source_world_set_sector_rules_state_result.content_seen', 'source_world_set_sector_rules_state_result.skipped_dark', 'source_world_set_sector_rules_state_result.limit_map_area', 'source_world_set_sector_rules_state_result.cloud_color', 'source_world_set_sector_rules_state_result.env', 'source_world_set_sector_rules_state_result.apply_rules_generate', 'source_world_set_sector_rules_state_result.save_info_called']


class C08WorldSetSectorRulesTests(unittest.TestCase):
    def test_c08_world_set_sector_rules_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.setSectorRules(Sector,boolean)', ledger['N2838']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2838']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_set_sector_rules_state', ledger['N2838']['godot_owner'])
        self.assertIn('/root/C08WorldSetSectorRulesProof', ledger['N2838']['runtime_proof'])
        for name in ['test_c08_world_set_sector_rules_registration', 'test_all_c08_world_set_sector_rules_input_evidence_is_exact', 'test_world_set_sector_rules_state', 'test_reference_graph_and_actual_c08_world_set_sector_rules']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2838']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWorldState.source_world_set_sector_rules_state'))
        self.assertTrue(ledger['N2838']['deferred_exprs'])

    def test_all_c08_world_set_sector_rules_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_set_sector_rules_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2838']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_set_sector_rules_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_world_set_sector_rules_state(sector: Dictionary, save_info: bool, tiles: Array, limit_map_area: bool) -> Dictionary:', state)
        self.assertLess(state.index('static func source_world_load_sector_params_state('), state.index('source_world_set_sector_rules_state('))
        self.assertLess(state.index('source_world_set_sector_rules_state('), state.index('static func source_world_filter_context_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_set_sector_rules(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldSetSectorRulesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_SET_SECTOR_RULES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

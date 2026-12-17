import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldLoadMapRulesProof.gd'

PROOF_KEYS = ['custom_loader_short_circuit', 'load_throw_headless', 'load_throw_ui', 'no_spawn_default', 'pvp_two_cores', 'attack_mode', 'headless_no_cores_throw', 'valid_map_clean']

EXPECTED_EXPRS = ['    public void loadMap(Map map, Rules checkRules){', '        if(customMapLoaders.containsKey(map)){', '            customMapLoaders.get(map).run();', '            SaveIO.load(map.file, new FilterContext(map));', '                ui.showErrorMessage("@map.invalid");', '                Core.app.post(() -> state.set(State.menu));', '                invalidMap = true;', '            generating = false;', '        invalidMap = false;', '            if(state.teams.cores(checkRules.defaultTeam).size == 0 && !checkRules.pvp){', '                ui.showErrorMessage(Core.bundle.format("map.nospawn", checkRules.defaultTeam.coloredName()));', '            }else if(checkRules.pvp){ //pvp maps need two cores to be valid', '                if(state.teams.getActive().count(TeamData::hasCore) < 2){', '                    ui.showErrorMessage("@map.nospawn.pvp");', '            }else if(checkRules.attackMode){ //attack maps need two cores to be valid', '                invalidMap = state.rules.waveTeam.data().noCores();', '                    ui.showErrorMessage(Core.bundle.format("map.nospawn.attack", checkRules.waveTeam.coloredName()));', '            invalidMap = !state.teams.getActive().contains(TeamData::hasCore);', '                throw new MapException(map, "Map has no cores!");', '        if(invalidMap) Core.app.post(() -> state.set(State.menu));']

INPUT_SYMBOLS = ['source_world_load_map_rules_state_input.map', 'source_world_load_map_rules_state_input.check_rules', 'source_world_load_map_rules_state_input.context', 'source_world_load_map_rules_state_result.ops', 'source_world_load_map_rules_state_result.invalid_map', 'source_world_load_map_rules_state_result.generating', 'source_world_load_map_rules_state_result.state_map', 'source_world_load_map_rules_state_result.throws', 'source_world_load_map_rules_state_result.error']


class C08WorldLoadMapRulesTests(unittest.TestCase):
    def test_c08_world_load_map_rules_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.loadMap(Map,Rules)', ledger['N2838']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2838']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_load_map_rules_state', ledger['N2838']['godot_owner'])
        self.assertIn('/root/C08WorldLoadMapRulesProof', ledger['N2838']['runtime_proof'])
        for name in ['test_c08_world_load_map_rules_registration', 'test_all_c08_world_load_map_rules_input_evidence_is_exact', 'test_world_load_map_rules_state', 'test_reference_graph_and_actual_c08_world_load_map_rules']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2838']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWorldState.source_world_load_map_rules_state'))
        self.assertTrue(ledger['N2838']['deferred_exprs'])

    def test_all_c08_world_load_map_rules_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_load_map_rules_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2838']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_load_map_rules_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_world_load_map_rules_state(map: Variant, check_rules: Dictionary, context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('static func source_world_load_map_state('), state.index('source_world_load_map_rules_state('))
        self.assertLess(state.index('source_world_load_map_rules_state('), state.index('static func source_world_add_darkness_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_load_map_rules(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldLoadMapRulesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_LOAD_MAP_RULES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

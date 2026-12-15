import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapRulesWithRulesProof.gd'

PROOF_KEYS = ['hack_substring_removed', 'default_empty_object', 'serpulo_scorching_erekir', 'null_planet_serpulo', 'empty_spawns_waves', 'throw_fresh_rules', 'base_passed_identity', 'nonempty_spawns_kept']

EXPECTED_EXPRS = ['    public Rules rules(Rules base){', '            Rules result = JsonIO.read(Rules.class, base, tags.get("rules", "{}").replace("teams:{2:{infiniteAmmo:true}},", ""));', '            if(result.planet == Planets.serpulo && result.hasEnv(Env.scorching)){', '                result.planet = Planets.erekir;', '            if(result.planet == null) result.planet = Planets.serpulo;', '            if(result.spawns.isEmpty()) result.spawns = Vars.waves.get();', '            return new Rules();']

INPUT_SYMBOLS = ['source_map_rules_with_rules_state_input.tags', 'source_map_rules_with_rules_state_input.parsed', 'source_map_rules_with_rules_state_result.rules', 'source_map_rules_with_rules_state_result.replaced_string']


class C08MapRulesWithRulesTests(unittest.TestCase):
    def test_c08_map_rules_with_rules_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Map.rules(Rules)', ledger['N2803']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2803']['source_symbols'])
        self.assertIn('SourceMapState.source_map_rules_with_rules_state', ledger['N2803']['godot_owner'])
        self.assertIn('/root/C08MapRulesWithRulesProof', ledger['N2803']['runtime_proof'])
        for name in ['test_c08_map_rules_with_rules_registration', 'test_all_c08_map_rules_with_rules_input_evidence_is_exact', 'test_map_rules_with_rules_state', 'test_reference_graph_and_actual_c08_map_rules_with_rules']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2803']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapState.source_map_rules_with_rules_state'))
        self.assertTrue(ledger['N2803']['deferred_exprs'])

    def test_all_c08_map_rules_with_rules_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_rules_with_rules_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2803']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_rules_with_rules_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_rules_with_rules_state(', state)
        self.assertLess(state.index('static func source_map_rules_state('), state.index('static func source_map_rules_with_rules_state('))
        self.assertLess(state.index('static func source_map_rules_with_rules_state('), state.index('static func source_map_filters_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_rules_with_rules(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapRulesWithRulesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_RULES_WITH_RULES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

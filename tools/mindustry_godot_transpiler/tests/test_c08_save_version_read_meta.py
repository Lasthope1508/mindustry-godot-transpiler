import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionReadMetaProof.gd'

PROOF_KEYS = ['wave_tick_parse', 'wavetime_default', 'json_callee_texts', 'spawns_replaced', 'sector_apply_rules', 'planet_replace', 'headless_skips_player', 'map_fallback']

EXPECTED_EXPRS = ['    public void readMeta(DataInput stream, WorldContext context) throws IOException{', '        state.wave = map.getInt("wave");', '        state.wavetime = map.getFloat("wavetime", state.rules.waveSpacing);', '        state.tick = map.getFloat("tick");', '        state.stats = JsonIO.read(GameStats.class, map.get("stats", "{}"));', '        state.rules = JsonIO.read(Rules.class, map.get("rules", "{}"));', '        state.mapLocales = JsonIO.read(MapLocales.class, map.get("locales", "{}"));', '        if(state.rules.spawns.isEmpty()) state.rules.spawns = waves.get();', '        if(context.getSector() != null){', '            state.rules.sector = context.getSector();', '                state.rules.sector.planet.applyRules(state.rules);', '        if(state.rules.planet == Planets.serpulo && state.rules.hasEnv(Env.scorching)){', '            state.rules.planet = Planets.erekir;']

INPUT_SYMBOLS = ['source_save_version_read_meta_state_input.map', 'source_save_version_read_meta_state_input.wave_spacing', 'source_save_version_read_meta_state_input.stats', 'source_save_version_read_meta_state_input.rules', 'source_save_version_read_meta_state_input.locales', 'source_save_version_read_meta_state_input.rules_spawns_empty', 'source_save_version_read_meta_state_input.waves_spawns', 'source_save_version_read_meta_state_input.sector', 'source_save_version_read_meta_state_input.rules_planet', 'source_save_version_read_meta_state_input.rules_has_scorching', 'source_save_version_read_meta_state_input.headless', 'source_save_version_read_meta_state_input.controlled_type', 'source_save_version_read_meta_state_input.default_team_id', 'source_save_version_read_meta_state_input.net_client', 'source_save_version_read_meta_state_input.control_groups', 'source_save_version_read_meta_state_input.control_groups_length', 'source_save_version_read_meta_state_input.matched_map', 'source_save_version_read_meta_state_result.ops', 'source_save_version_read_meta_state_result.wave', 'source_save_version_read_meta_state_result.wavetime', 'source_save_version_read_meta_state_result.tick', 'source_save_version_read_meta_state_result.stats', 'source_save_version_read_meta_state_result.rules', 'source_save_version_read_meta_state_result.locales', 'source_save_version_read_meta_state_result.spawns_replaced', 'source_save_version_read_meta_state_result.sector', 'source_save_version_read_meta_state_result.planet', 'source_save_version_read_meta_state_result.view', 'source_save_version_read_meta_state_result.controlled_type', 'source_save_version_read_meta_state_result.player_team_id', 'source_save_version_read_meta_state_result.control_groups', 'source_save_version_read_meta_state_result.map', 'source_save_version_read_meta_state_result.map_name_lookup', 'source_save_version_read_meta_state_result.completed']


class C08SaveVersionReadMetaTests(unittest.TestCase):
    def test_c08_save_version_read_meta_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.readMeta(DataInput, WorldContext)', ledger['N2797']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2797']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_read_meta_state', ledger['N2797']['godot_owner'])
        self.assertIn('/root/C08SaveVersionReadMetaProof', ledger['N2797']['runtime_proof'])
        for name in ['test_c08_save_version_read_meta_registration', 'test_all_c08_save_version_read_meta_input_evidence_is_exact', 'test_save_version_read_meta_state', 'test_reference_graph_and_actual_c08_save_version_read_meta']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2797']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_meta_state'))
        self.assertTrue(ledger['N2797']['deferred_exprs'])

    def test_all_c08_save_version_read_meta_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_meta_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2797']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_read_meta_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_read_meta_state(', state)
        self.assertLess(state.index('static func source_save_version_write_meta_state('), state.index('static func source_save_version_read_meta_state('))
        self.assertLess(state.index('static func source_save_version_read_meta_state('), state.index('static func source_save_version_write_map_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_read_meta(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionReadMetaProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_READ_META_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

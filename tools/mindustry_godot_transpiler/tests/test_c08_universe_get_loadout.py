import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseGetLoadoutProof.gd'

PROOF_KEYS = ['null_basic_shard', 'find_match', 'find_skips_null_file', 'first_fallback', 'empty_null', 'settings_key', 'identity_same', 'input_not_mutated']
EXPECTED_EXPRS = ['    public Schematic getLoadout(CoreBlock core){', '        if(schematics == null) return Loadouts.basicShard;', '        String file = Core.settings.getString("lastloadout-" + core.name, "");', '        Seq<Schematic> all = schematics.getLoadouts(core);', '        Schematic schem = all.find(s -> s.file != null && s.file.nameWithoutExtension().equals(file));', '        return schem == null ? all.any() ? all.first() : null : schem;']
SYMBOLS = ['source_universe_get_loadout_state_input.schematics_null', 'source_universe_get_loadout_state_input.core_name', 'source_universe_get_loadout_state_input.settings_file', 'source_universe_get_loadout_state_input.loadouts', 'source_universe_get_loadout_state_input.basic_shard', 'source_universe_get_loadout_state_result.loadout', 'source_universe_get_loadout_state_result.settings_key', 'source_universe_get_loadout_state_result.found', 'source_universe_get_loadout_state_result.used_first']


class C08UniverseGetLoadoutTests(unittest.TestCase):
    def test_c08_universe_get_loadout_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.getLoadout(CoreBlock)', ledger['N2742']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2742']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_get_loadout_state', ledger['N2742']['godot_owner'])
        self.assertIn('/root/C08UniverseGetLoadoutProof', ledger['N2742']['runtime_proof'])
        for name in ['test_c08_universe_get_loadout_registration', 'test_all_c08_universe_get_loadout_input_evidence_is_exact', 'test_universe_get_loadout_state', 'test_reference_graph_and_actual_c08_universe_get_loadout']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2742']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUniverseState.source_universe_get_loadout_state'))
        self.assertTrue(ledger['N2742']['deferred_exprs'])

    def test_all_c08_universe_get_loadout_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_get_loadout_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Universe.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2742']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_universe_get_loadout_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_universe_get_loadout_state(', state)
        self.assertLess(state.index('static func source_universe_get_last_loadout_state('), state.index('static func source_universe_get_loadout_state('))
        self.assertLess(state.index('static func source_universe_get_loadout_state('), state.index('static func source_universe_update_net_seconds_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_get_loadout(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseGetLoadoutProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_GET_LOADOUT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

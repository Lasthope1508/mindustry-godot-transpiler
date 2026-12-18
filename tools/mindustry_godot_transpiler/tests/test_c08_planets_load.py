import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetsLoadProof.gd'

PROOF_KEYS = ['full_count_order', 'tantros_fifth', 'parents', 'asteroid_legs', 'serpulo_sixth', 'throw_first_leg', 'throw_last_leg', 'no_throw_past_end']

EXPECTED_EXPRS = ['    public static void load(){', '        sun = new Planet("sun", null, 4f){{', '        erekir = new Planet("erekir", sun, 1f, 2){{', '        gier = makeAsteroid("gier", erekir, Blocks.ferricStoneWall, Blocks.carbonWall, -5, 0.4f, 7, 1f, gen -> {', '        notva = makeAsteroid("notva", sun, Blocks.ferricStoneWall, Blocks.beryllicStoneWall, -4, 0.55f, 9, 1.3f, gen -> {', '        tantros = new Planet("tantros", sun, 1f, 2){{', '        serpulo = new Planet("serpulo", sun, 1f, 3){{', '        verilus = makeAsteroid("verilus", sun, Blocks.stoneWall, Blocks.iceWall, -1, 0.5f, 12, 2f, gen -> {']

INPUT_SYMBOLS = ['source_planets_load_state_input.throw_at', 'source_planets_load_state_input.error', 'source_planets_load_state_result.assignments', 'source_planets_load_state_result.content_names', 'source_planets_load_state_result.parents', 'source_planets_load_state_result.throws', 'source_planets_load_state_result.completed']


class C08PlanetsLoadTests(unittest.TestCase):
    def test_c08_planets_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planets.load()', ledger['N2843']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2843']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planets_load_state', ledger['N2843']['godot_owner'])
        self.assertIn('/root/C08PlanetsLoadProof', ledger['N2843']['runtime_proof'])
        for name in ['test_c08_planets_load_registration', 'test_all_c08_planets_load_input_evidence_is_exact', 'test_planets_load_state', 'test_reference_graph_and_actual_c08_planets_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2843']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planets_load_state'))
        self.assertTrue(ledger['N2843']['deferred_exprs'])

    def test_all_c08_planets_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planets_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/Planets.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2843']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planets_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planets_load_state(', state)
        self.assertLess(state.index('static func source_status_effects_load_state('), state.index('static func source_planets_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planets_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetsLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANETS_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

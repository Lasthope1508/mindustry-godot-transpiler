import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectsLoadProof.gd'

PROOF_KEYS = ['full_count_order', 'spore_slowed_name', 'electrified_before_spore', 'init_pairs', 'tarred_affinities', 'throw_first_leg', 'throw_last_leg', 'no_throw_past_end']

EXPECTED_EXPRS = ['    public static void load(){', '        none = new StatusEffect("none");', '        burning = new StatusEffect("burning"){{', '        freezing = new StatusEffect("freezing"){{', '        unmoving = new StatusEffect("unmoving"){{', '        slow = new StatusEffect("slow"){{', '        fast = new StatusEffect("fast"){{', '        wet = new StatusEffect("wet"){{', '        muddy = new StatusEffect("muddy"){{', '        melting = new StatusEffect("melting"){{', '        sapped = new StatusEffect("sapped"){{', '        electrified = new StatusEffect("electrified"){{', '        sporeSlowed = new StatusEffect("spore-slowed"){{', '        tarred = new StatusEffect("tarred"){{', '        overdrive = new StatusEffect("overdrive"){{', '        overclock = new StatusEffect("overclock"){{', '        shielded = new StatusEffect("shielded"){{', '        boss = new StatusEffect("boss"){{', '        shocked = new StatusEffect("shocked"){{', '        blasted = new StatusEffect("blasted"){{', '        corroded = new StatusEffect("corroded"){{', '        disarmed = new StatusEffect("disarmed"){{', '        invincible = new StatusEffect("invincible"){{', '        dynamic = new StatusEffect("dynamic"){{']

INPUT_SYMBOLS = ['source_status_effects_load_state_input.throw_at', 'source_status_effects_load_state_input.error', 'source_status_effects_load_state_result.assignments', 'source_status_effects_load_state_result.content_names', 'source_status_effects_load_state_result.init_pairs', 'source_status_effects_load_state_result.throws', 'source_status_effects_load_state_result.completed']


class C08StatusEffectsLoadTests(unittest.TestCase):
    def test_c08_status_effects_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('StatusEffects.load()', ledger['N2843']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2843']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_status_effects_load_state', ledger['N2843']['godot_owner'])
        self.assertIn('/root/C08StatusEffectsLoadProof', ledger['N2843']['runtime_proof'])
        for name in ['test_c08_status_effects_load_registration', 'test_all_c08_status_effects_load_input_evidence_is_exact', 'test_status_effects_load_state', 'test_reference_graph_and_actual_c08_status_effects_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2843']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effects_load_state'))
        self.assertTrue(ledger['N2843']['deferred_exprs'])

    def test_all_c08_status_effects_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effects_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/StatusEffects.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2843']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effects_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_status_effects_load_state(', state)
        self.assertLess(state.index('static func source_weathers_load_state('), state.index('static func source_status_effects_load_state('))
        self.assertLess(state.index('static func source_status_effects_load_state('), state.index('static func source_planets_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effects_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectsLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECTS_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

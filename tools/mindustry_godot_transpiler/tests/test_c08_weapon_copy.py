import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeaponCopyProof.gd'

PROOF_KEYS = ['returns_clone_verbatim', 'null_clone_returns_null', 'shallow_shared_fields', 'clone_not_supported_wrapped', 'other_throw_propagates_verbatim', 'clean_flags_on_success', 'result_is_clone_not_original', 'cause_only_on_wrap']

EXPECTED_EXPRS = ['    public Weapon copy(){', '        try{', '            return (Weapon)clone();', '        }catch(CloneNotSupportedException suck){', '            throw new RuntimeException("very good language design", suck);']

INPUT_SYMBOLS = ['source_weapon_copy_state_input.weapon', 'source_weapon_copy_state_input.clone_result', 'source_weapon_copy_state_input.clone_throws_clone_not_supported', 'source_weapon_copy_state_input.clone_throws_other', 'source_weapon_copy_state_result.result', 'source_weapon_copy_state_result.shallow_shared_fields', 'source_weapon_copy_state_result.thrown_error', 'source_weapon_copy_state_result.thrown_message', 'source_weapon_copy_state_result.thrown_cause', 'source_weapon_copy_state_result.thrown_stage']


class C08WeaponCopyTests(unittest.TestCase):
    def test_c08_weapon_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weapon.copy()', ledger['N2917']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2917']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_weapon_copy_state', ledger['N2917']['godot_owner'])
        self.assertIn('/root/C08WeaponCopyProof', ledger['N2917']['runtime_proof'])
        for name in ['test_c08_weapon_copy_registration', 'test_all_c08_weapon_copy_input_evidence_is_exact', 'test_weapon_copy_state', 'test_reference_graph_and_actual_c08_weapon_copy']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2917']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_copy_state'))
        self.assertTrue(ledger['N2917']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2917']['deferred_exprs']))

    def test_all_c08_weapon_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_copy_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2917']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weapon_copy_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weapon_copy_state(', state)
        self.assertLess(state.index('static func source_weapon_flip_state('), state.index('static func source_weapon_copy_state('))
        self.assertLess(state.index('static func source_weapon_copy_state('), state.index('static func source_weapon_init_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weapon_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeaponCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEAPON_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

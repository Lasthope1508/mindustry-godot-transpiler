import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemIsOnPlanetProof.gd'

PROOF_KEYS = ['is_on_planet_true_when_visible', 'is_on_planet_false_when_hidden', 'is_on_planet_false_when_super_false', 'is_on_planet_false_when_both_bad', 'is_on_planet_one_key_envelope', 'is_on_planet_result_is_bool', 'is_on_planet_deterministic', 'is_on_planet_stateless_across_calls']

EXPECTED_EXPRS = ['    public boolean isOnPlanet(Planet planet){', "        //hidden items should not appear on any planet's resource selection screen", '        return super.isOnPlanet(planet) && !hidden;', 'public class Item extends UnlockableContent implements Senseable{']


class C08ItemIsOnPlanetTests(unittest.TestCase):
    def test_c08_item_is_on_planet_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Item.isOnPlanet(Planet) (type/Item.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'Item.isOnPlanet(Planet)',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_item_is_on_planet_state_input.super_is_on_planet', 'source_item_is_on_planet_state_input.hidden', 'source_item_is_on_planet_state_result.is_on_planet']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_is_on_planet_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemIsOnPlanetProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_item_is_on_planet_registration', 'test_all_c08_item_is_on_planet_input_evidence_is_exact', 'test_item_is_on_planet_state', 'test_reference_graph_and_actual_c08_item_is_on_planet']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_item_is_on_planet_state_input.super_is_on_planet', 'source_item_is_on_planet_state_input.hidden', 'source_item_is_on_planet_state_result.is_on_planet']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_is_on_planet_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_item_is_on_planet_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_item_is_on_planet_state_input.super_is_on_planet', 'source_item_is_on_planet_state_input.hidden', 'source_item_is_on_planet_state_result.is_on_planet']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_is_on_planet_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Item.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_is_on_planet_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # Item.isOnPlanet(Planet) (type/Item.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_item_is_on_planet_state(super_is_on_planet: bool, hidden: bool) -> Dictionary:', state_text)
        self.assertIn('return {"is_on_planet": super_is_on_planet and not hidden}', state_text)
        self.assertLess(state_text.index('static func source_unlockable_content_show_unlock_state'), state_text.index('static func source_item_is_on_planet_state'))
        self.assertLess(state_text.index('static func source_item_is_on_planet_state'), state_text.index('static func source_item_is_hidden_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_is_on_planet(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemIsOnPlanetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_IS_ON_PLANET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

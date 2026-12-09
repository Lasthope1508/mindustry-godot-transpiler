import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentGetLogicIdProof.gd'

PROOF_KEYS = [
    'logic_id_returns_lookup_value',
    'logic_id_zero',
    'logic_id_large_value',
    'logic_id_is_int',
    'logic_id_returns_one_key_envelope',
    'logic_id_result_has_logic_id_key',
    'logic_id_deterministic',
    'logic_id_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public int getLogicId(){',
    '        return logicVars.lookupLogicId(this);',
    'public abstract class UnlockableContent extends MappableContent{',
]


class C08UnlockableContentGetLogicIdTests(unittest.TestCase):
    def test_c08_unlockable_content_get_logic_id_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnlockableContent.getLogicId() (UnlockableContent.java:136-137) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'UnlockableContent.getLogicId()',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_unlockable_content_get_logic_id_state_input.logic_id',
            'source_unlockable_content_get_logic_id_state_result.logic_id',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_unlockable_content_get_logic_id_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnlockableContentGetLogicIdProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_unlockable_content_get_logic_id_registration',
            'test_all_c08_unlockable_content_get_logic_id_input_evidence_is_exact',
            'test_unlockable_content_get_logic_id_state',
            'test_reference_graph_and_actual_c08_unlockable_content_get_logic_id',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_unlockable_content_get_logic_id_state_input.logic_id',
            'source_unlockable_content_get_logic_id_state_result.logic_id',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_get_logic_id_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_unlockable_content_get_logic_id_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_unlockable_content_get_logic_id_state_input.logic_id',
            'source_unlockable_content_get_logic_id_state_result.logic_id',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_get_logic_id_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_get_logic_id_state(self):
        gd_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # UnlockableContent.getLogicId() (UnlockableContent.java:136-137):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_unlockable_content_get_logic_id_state(logic_id: int) -> Dictionary:', gd_state)
        self.assertIn('return {"logic_id": logic_id}', gd_state)
        self.assertLess(gd_state.index('static func source_unlockable_content_is_on_planet_state('), gd_state.index('static func source_unlockable_content_get_logic_id_state('))
        self.assertLess(gd_state.index('static func source_unlockable_content_get_logic_id_state('), gd_state.index('static func source_unlockable_content_display_description_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_get_logic_id(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentGetLogicIdProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_GET_LOGIC_ID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

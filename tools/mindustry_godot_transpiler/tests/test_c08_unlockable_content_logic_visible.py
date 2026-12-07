import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
LOGIC_VISIBLE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentLogicVisibleProof.gd'

# UnlockableContent.logicVisible()
# (UnlockableContent.java:238-240) is a
# zero-param delegate: it returns the negation
# of the virtual isHidden() call. The GD port
# delegates into the GD isHidden function of
# this same slice (the base default, constantly
# false), so logicVisible is constantly true.
# The proof pins the constant, the agreement
# with the GD callee's negation, the real
# TYPE_BOOL result and the one-key envelope.
PROOF_KEYS = [
    'logic_visible_constant_true',
    'logic_visible_matches_is_hidden_negation',
    'logic_visible_returns_one_key_envelope',
    'logic_visible_returns_bool_not_int',
    'logic_visible_true_not_int_one',
    'logic_visible_deterministic',
    'logic_visible_result_has_logic_visible_key',
    'logic_visible_not_false',
]

EXPECTED_EXPRS = [
    '    public boolean logicVisible(){',
    '        return !isHidden();',
    'public abstract class UnlockableContent extends MappableContent{',
]


class C08UnlockableContentLogicVisibleTests(unittest.TestCase):
    def test_c08_unlockable_content_logic_visible_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnlockableContent.logicVisible()
        # (UnlockableContent.java:238-240) is the
        # fourth and last of the four bundled
        # methods of N2605 (C8-25 BACKUP-E, the
        # UnlockableContent quad): a zero-param
        # delegate, `return !isHidden();` -- the
        # GD function delegates into the GD
        # isHidden function of this same slice
        # (E3, the base default) instead of
        # duplicating its constant (the same
        # internal-delegate shape as
        # Content.isModded -> isVanilla in C8-24
        # SLOT-C). This slice is CLEAN -- the
        # decl+return pair is 0-hit in the
        # ledger, no twin-register. The N2605
        # ledger entry is shared by all four
        # bundled methods, so this test asserts
        # its own method/symbols/proof are present
        # in the combined entry (combined
        # java_method, godot_owner and
        # runtime_proof use the "; " separator
        # precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596/N2597/N2598/N2599/
        # N2603/N2604).
        self.assertIn(
            'UnlockableContent.logicVisible()',
            ledger['N2605']['java_method'],
        )
        self.assertIn(
            'source_unlockable_content_logic_visible_state_result.logic_visible',
            ledger['N2605']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_unlockable_content_logic_visible_state',
            ledger['N2605']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnlockableContentLogicVisibleProof',
            ledger['N2605']['runtime_proof'],
        )
        for name in [
            'test_c08_unlockable_content_logic_visible_registration',
            'test_all_c08_unlockable_content_logic_visible_input_evidence_is_exact',
            'test_unlockable_content_logic_visible_state',
            'test_reference_graph_and_actual_c08_unlockable_content_logic_visible',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2605']['tests'])
        for symbol_name in [
            'source_unlockable_content_logic_visible_state_result.logic_visible',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/ctype/UnlockableContent.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_logic_visible_state'))
        self.assertTrue(ledger['N2605']['deferred_exprs'])

    def test_all_c08_unlockable_content_logic_visible_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_unlockable_content_logic_visible_state_result.logic_visible',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_logic_visible_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2605']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_logic_visible_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # UnlockableContent.logicVisible()
        # (UnlockableContent.java:238-240): a
        # zero-param delegate --
        # `return !isHidden();` -- the GD function
        # calls the GD isHidden function of this
        # slice and negates its envelope value; it
        # does NOT duplicate the constant false.
        # The result is a real TYPE_BOOL in the
        # one-key envelope {"logic_visible": ...}.
        # TRAP (the N2583 lesson): bool != int is
        # a script error in GDScript 4.6, so
        # proofs compare bools with typeof, never
        # `!=`.
        self.assertIn('static func source_unlockable_content_logic_visible_state() -> Dictionary:', registry_state)
        self.assertIn('return {"logic_visible": not source_unlockable_content_is_hidden_state()["is_hidden"]}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Bundle order (draft C8-25 section 5):
        # Java order in class -- logicVisible
        # (238) is the last function of the N2605
        # bundle, right after isHidden (229); the
        # whole bundle sits before the N2584
        # toString family (item_to_string, its
        # first function), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_unlockable_content_is_hidden_state('),
            registry_state.index('static func source_unlockable_content_logic_visible_state('),
        )
        self.assertLess(
            registry_state.index('static func source_unlockable_content_logic_visible_state('),
            registry_state.index('static func source_item_to_string_state('),
        )
        proof = LOGIC_VISIBLE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_logic_visible(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentLogicVisibleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_LOGIC_VISIBLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

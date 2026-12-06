import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
CATEGORY_NEXT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CategoryNextProof.gd'

# Category has exactly 10 values in declaration
# order (Category.java:4-22): turret=0,
# production=1, distribution=2, liquid=3,
# power=4, defense=5, crafting=6, units=7,
# effect=8, logic=9. next() wraps: ordinal 9
# -> turret, ordinal 0 -> production.
PROOF_KEYS = [
    'next_ordinal_nine_is_turret',
    'next_ordinal_zero_is_production',
    'next_ordinal_four_is_defense',
    'next_ordinal_eight_is_logic',
    'next_result_is_string',
    'next_returns_one_key_envelope',
    'next_envelope_value',
    'next_deterministic',
]

EXPECTED_EXPRS = [
    '    public Category next(){',
    '        return all[(ordinal() + 1) % all.length];',
    '    }',
]


class C08CategoryNextTests(unittest.TestCase):
    def test_c08_category_next_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Category.next() (Category.java:31-33) is
        # the second of the four bundled methods of
        # N2599 (C8-24 BACKUP-D, the Category +
        # showUnlock pairs): a pure enum step-forward,
        # `return all[(ordinal() + 1) % all.length];`
        # -- the frame passes only the precomputed
        # int ordinal of the receiver, never a live
        # Category enum. The GD function keeps the
        # 10 names in exact enum order and indexes
        # with (ordinal + 1) % 10. This slice is
        # CLEAN -- its body is 0-hit in the ledger,
        # no twin-register, no deferred reserves
        # it. The N2599 ledger entry is shared by
        # all four bundled methods, so this test
        # asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof
        # use the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596/N2597/N2598).
        self.assertIn(
            'Category.next()',
            ledger['N2599']['java_method'],
        )
        self.assertIn(
            'source_category_next_state_input.ordinal',
            ledger['N2599']['source_symbols'],
        )
        self.assertIn(
            'source_category_next_state_result.next',
            ledger['N2599']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_category_next_state',
            ledger['N2599']['godot_owner'],
        )
        self.assertIn(
            '/root/C08CategoryNextProof',
            ledger['N2599']['runtime_proof'],
        )
        for name in [
            'test_c08_category_next_registration',
            'test_all_c08_category_next_input_evidence_is_exact',
            'test_category_next_state',
            'test_reference_graph_and_actual_c08_category_next',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2599']['tests'])
        for symbol_name in [
            'source_category_next_state_input.ordinal',
            'source_category_next_state_result.next',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/type/Category.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_category_next_state'))
        self.assertTrue(ledger['N2599']['deferred_exprs'])

    def test_all_c08_category_next_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_category_next_state_input.ordinal',
            'source_category_next_state_result.next',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_category_next_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Category.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2599']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_category_next_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # Category.next() (Category.java:31-33):
        # a pure enum step-forward -- `return all[
        # (ordinal() + 1) % all.length];` -- the GD
        # function takes the precomputed int
        # `ordinal` and returns the NAME of the
        # next value in the one-key envelope
        # {"next": ...} (a String, NOT the ordinal
        # int -- the ContentType string precedent).
        # The 10 names live in exact enum order in
        # the GD function, indexed with
        # (ordinal + 1) % 10.
        self.assertIn('static func source_category_next_state(ordinal: int) -> Dictionary:', registry_state)
        self.assertIn('return {"next": names[(ordinal + 1) % 10]}', registry_state)
        # Bundle order (draft C8-24 section 4):
        # alphabetical class name, then Java order
        # in class -- Category prev (27) comes
        # BEFORE Category next (31), which comes
        # BEFORE StatusEffect showUnlock (140),
        # which comes BEFORE UnlockableContent
        # showUnlock (234); the whole bundle sits
        # right after the N2598 minfo trio
        # (is_modded, the last N2598 function) and
        # before the N2583 isHidden family
        # (item_is_hidden, its first function),
        # pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_category_prev_state('),
            registry_state.index('static func source_category_next_state('),
        )
        self.assertLess(
            registry_state.index('static func source_category_next_state('),
            registry_state.index('static func source_status_effect_show_unlock_state('),
        )
        proof = CATEGORY_NEXT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_category_next(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CategoryNextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CATEGORY_NEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

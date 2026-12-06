import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
SHOW_UNLOCK_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectShowUnlockProof.gd'

# StatusEffect.showUnlock() (StatusEffect.java:
# 140-142) is a zero-param constant override of
# the UnlockableContent base default: it always
# returns false, so no unlock toast is shown for
# status effects. The proof pins the constant,
# the real TYPE_BOOL result and the one-key
# envelope (the N2583 Weather/Planet zero-param
# constant shape).
PROOF_KEYS = [
    'show_unlock_constant_false',
    'show_unlock_returns_one_key_envelope',
    'show_unlock_returns_bool_not_int',
    'show_unlock_false_not_int_zero',
    'show_unlock_deterministic',
    'show_unlock_stateless_across_calls',
    'show_unlock_result_has_show_unlock_key',
    'show_unlock_not_true',
]

EXPECTED_EXPRS = [
    '    public boolean showUnlock(){',
    '        return false;',
    'public class StatusEffect extends UnlockableContent{',
]


class C08StatusEffectShowUnlockTests(unittest.TestCase):
    def test_c08_status_effect_show_unlock_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # StatusEffect.showUnlock()
        # (StatusEffect.java:140-142) is the third
        # of the four bundled methods of N2599
        # (C8-24 BACKUP-D, the Category + showUnlock
        # pairs): a zero-param constant override,
        # `return false;` -- the base
        # UnlockableContent.showUnlock() (N2599 D3)
        # returns true, this override returns
        # false. This slice is CLEAN -- its body is
        # 0-hit in the ledger, no twin-register, no
        # deferred reserves it. The shared decl
        # `public boolean showUnlock(){` with D3 is
        # decl-share only, NOT a twin (the N2493
        # precedent: the decl+return pair is
        # empty). The N2599 ledger entry is shared
        # by all four bundled methods, so this test
        # asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof
        # use the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596/N2597/N2598).
        self.assertIn(
            'StatusEffect.showUnlock()',
            ledger['N2599']['java_method'],
        )
        self.assertIn(
            'source_status_effect_show_unlock_state_result.show_unlock',
            ledger['N2599']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_status_effect_show_unlock_state',
            ledger['N2599']['godot_owner'],
        )
        self.assertIn(
            '/root/C08StatusEffectShowUnlockProof',
            ledger['N2599']['runtime_proof'],
        )
        for name in [
            'test_c08_status_effect_show_unlock_registration',
            'test_all_c08_status_effect_show_unlock_input_evidence_is_exact',
            'test_status_effect_show_unlock_state',
            'test_reference_graph_and_actual_c08_status_effect_show_unlock',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2599']['tests'])
        for symbol_name in [
            'source_status_effect_show_unlock_state_result.show_unlock',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/type/StatusEffect.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_show_unlock_state'))
        self.assertTrue(ledger['N2599']['deferred_exprs'])

    def test_all_c08_status_effect_show_unlock_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_status_effect_show_unlock_state_result.show_unlock',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_show_unlock_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2599']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_show_unlock_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # StatusEffect.showUnlock()
        # (StatusEffect.java:140-142): a zero-param
        # constant override -- `return false;` --
        # returned in the one-key envelope
        # {"show_unlock": false} as a real
        # TYPE_BOOL. TRAP (the N2583 lesson): bool
        # != int is a script error in GDScript 4.6,
        # so proofs compare bools with typeof,
        # never `!=`.
        self.assertIn('static func source_status_effect_show_unlock_state() -> Dictionary:', registry_state)
        self.assertIn('return {"show_unlock": false}', registry_state)
        # Bundle order (draft C8-24 section 4):
        # alphabetical class name, then Java order
        # in class -- Category next (31) comes
        # BEFORE StatusEffect showUnlock (140),
        # which comes BEFORE UnlockableContent
        # showUnlock (234); the whole bundle sits
        # right after the N2598 minfo trio
        # (is_modded, the last N2598 function) and
        # before the N2583 isHidden family
        # (item_is_hidden, its first function),
        # pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_category_next_state('),
            registry_state.index('static func source_status_effect_show_unlock_state('),
        )
        self.assertLess(
            registry_state.index('static func source_status_effect_show_unlock_state('),
            registry_state.index('static func source_unlockable_content_show_unlock_state('),
        )
        proof = SHOW_UNLOCK_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_show_unlock(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectShowUnlockProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_SHOW_UNLOCK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

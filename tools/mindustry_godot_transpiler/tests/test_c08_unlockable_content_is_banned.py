import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
IS_BANNED_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentIsBannedProof.gd'

# UnlockableContent.isBanned()
# (UnlockableContent.java:128-130) is a
# zero-param constant base default: it always
# returns false, so unlockable content is not
# banned unless a subclass override says
# otherwise (the UnitType override is live and
# is NOT ported here). The proof pins the
# constant, the real TYPE_BOOL result and the
# one-key envelope (the N2599 showUnlock /
# N2583 zero-param constant shape).
PROOF_KEYS = [
    'is_banned_constant_false',
    'is_banned_returns_one_key_envelope',
    'is_banned_returns_bool_not_int',
    'is_banned_false_not_int_zero',
    'is_banned_deterministic',
    'is_banned_stateless_across_calls',
    'is_banned_result_has_is_banned_key',
    'is_banned_not_true',
]

EXPECTED_EXPRS = [
    '    public boolean isBanned(){',
    '        return false;',
    'public abstract class UnlockableContent extends MappableContent{',
]


class C08UnlockableContentIsBannedTests(unittest.TestCase):
    def test_c08_unlockable_content_is_banned_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnlockableContent.isBanned()
        # (UnlockableContent.java:128-130) is the
        # first of the four bundled methods of
        # N2605 (C8-25 BACKUP-E, the
        # UnlockableContent quad): a zero-param
        # constant base default, `return false;`.
        # This slice is CLEAN -- the distinctive
        # decl+return pair is 0-hit in the ledger
        # (the generic literal `return false;`
        # alone is not a twin), no twin-register.
        # The decl `public boolean isBanned(){` is
        # quoted as evidence by N1630 (the live
        # Block.isBanned override) and N2140 --
        # decl-share only, NOT a twin (the N2493
        # precedent). Do NOT confuse it with the
        # UnitType.isBanned() override (live, NOT
        # ported here). The N2605 ledger entry is
        # shared by all four bundled methods, so
        # this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the
        # "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596/N2597/N2598/N2599/
        # N2603/N2604).
        self.assertIn(
            'UnlockableContent.isBanned()',
            ledger['N2605']['java_method'],
        )
        self.assertIn(
            'source_unlockable_content_is_banned_state_result.is_banned',
            ledger['N2605']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_unlockable_content_is_banned_state',
            ledger['N2605']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnlockableContentIsBannedProof',
            ledger['N2605']['runtime_proof'],
        )
        for name in [
            'test_c08_unlockable_content_is_banned_registration',
            'test_all_c08_unlockable_content_is_banned_input_evidence_is_exact',
            'test_unlockable_content_is_banned_state',
            'test_reference_graph_and_actual_c08_unlockable_content_is_banned',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2605']['tests'])
        for symbol_name in [
            'source_unlockable_content_is_banned_state_result.is_banned',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/ctype/UnlockableContent.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_is_banned_state'))
        self.assertTrue(ledger['N2605']['deferred_exprs'])

    def test_all_c08_unlockable_content_is_banned_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_unlockable_content_is_banned_state_result.is_banned',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_is_banned_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2605']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_is_banned_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # UnlockableContent.isBanned()
        # (UnlockableContent.java:128-130): a
        # zero-param constant base default --
        # `return false;` -- returned in the
        # one-key envelope {"is_banned": false}
        # as a real TYPE_BOOL. TRAP (the N2583
        # lesson): bool != int is a script error
        # in GDScript 4.6, so proofs compare bools
        # with typeof, never `!=`.
        self.assertIn('static func source_unlockable_content_is_banned_state() -> Dictionary:', registry_state)
        self.assertIn('return {"is_banned": false}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Bundle order (draft C8-25 section 5):
        # Java order in class -- isBanned (128) is
        # the first function of the N2605 bundle;
        # the whole bundle sits right after the
        # N2583 isHidden family (planet_is_hidden,
        # its last function) and before the N2584
        # toString family, pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_planet_is_hidden_state('),
            registry_state.index('static func source_unlockable_content_is_banned_state('),
        )
        self.assertLess(
            registry_state.index('static func source_unlockable_content_is_banned_state('),
            registry_state.index('static func source_unlockable_content_is_on_planet_state('),
        )
        proof = IS_BANNED_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_is_banned(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentIsBannedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_IS_BANNED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

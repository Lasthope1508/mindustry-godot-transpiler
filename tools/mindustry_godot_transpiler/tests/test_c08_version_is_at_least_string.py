import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
VERSION_STATE = ROOT / 'godot-mindustry/src/game/SourceVersionState.gd'
IS_AT_LEAST_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08VersionIsAtLeastStringProof.gd'

PROOF_KEYS = [
    'is_at_least_string_delegates_to_three_arg',
    'is_at_least_string_guard_build_non_positive',
    'is_at_least_string_null_or_empty',
    'is_at_least_string_dotted_branch',
    'is_at_least_string_no_dot_branch',
    'is_at_least_string_first_dot_only',
    'is_at_least_string_parse_int_arc_semantics',
    'is_at_least_string_returns_one_key_envelope',
]


class C08VersionIsAtLeastStringTests(unittest.TestCase):
    def test_c08_version_is_at_least_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2552']['godot_owner'], 'SourceVersionState.source_version_is_at_least_string_state')
        # Version.isAtLeast(String) (Version.java:59-61)
        # is a pure delegate: return isAtLeast(build,
        # revision, str) -- the Version static fields build
        # and revision are passed as the first two
        # arguments of the 3-arg overload (N2548, already
        # pushed, GD at SourceVersionState.gd:76). All
        # comparison logic -- the guard, the first-dot
        # rule, the branch asymmetry, the arc parse
        # semantics -- lives in the callee; this slice
        # copies no logic. The slice is CLEAN -- the
        # signature and the body line are 0-hit in the
        # ledger (only N2548 mentions `Version.isAtLeast`,
        # the 3-arg overload itself), no twin-register.
        self.assertEqual(
            ledger['N2552']['java_method'],
            'Version.isAtLeast(String)',
        )
        self.assertEqual(
            ledger['N2552']['source_symbols'],
            [
                'source_version_is_at_least_string_state_input.current_build',
                'source_version_is_at_least_string_state_input.current_revision',
                'source_version_is_at_least_string_state_input.version_string',
                'source_version_is_at_least_string_state_result.is_at_least',
            ],
        )
        for name in ledger['N2552']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/Version.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceVersionState.source_version_is_at_least_string_state'))
        self.assertEqual(ledger['N2552']['runtime_proof'], '/root/C08VersionIsAtLeastStringProof')
        self.assertEqual(
            ledger['N2552']['tests'],
            [
                'test_c08_version_is_at_least_string_registration',
                'test_all_c08_version_is_at_least_string_input_evidence_is_exact',
                'test_version_is_at_least_string_state',
                'test_reference_graph_and_actual_c08_version_is_at_least_string',
            ],
        )
        self.assertTrue(ledger['N2552']['deferred_exprs'])

    def test_all_c08_version_is_at_least_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2552']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceVersionState.source_version_is_at_least_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Version.java').read_text(encoding='utf-8')
        for expr in ledger['N2552']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_version_is_at_least_string_state(self):
        version_state = VERSION_STATE.read_text(encoding='utf-8')
        # Version.isAtLeast(String) (Version.java:59-61):
        # a pure delegate into source_version_is_at_least_state
        # (N2548) -- current_build/current_revision are the
        # Version static fields, passed here as parameters
        # (the same shape as buildString N2549 and combined
        # N2550, whose static fields are parameters too).
        # No logic is copied: the guard (build <= 0 || str
        # == null || str.isEmpty() -> true), the first-dot
        # rule, the branch asymmetry and the arc parse
        # semantics all live in the callee. The proof drives
        # the function with synthetic version strings (no
        # live game state) and pins the delegation itself
        # (same inputs give the same result as the 3-arg
        # function), the inherited guard, null/empty
        # strings, both branches, the first-dot rule, and
        # the arc parse semantics.
        self.assertIn('static func source_version_is_at_least_string_state(current_build: int, current_revision: int, version_string) -> Dictionary:', version_state)
        self.assertIn('return source_version_is_at_least_state(current_build, current_revision, version_string)', version_state)
        # Java order: isAtLeast(String) (Version.java:59)
        # comes BEFORE isAtLeast(int, int, String) (:64),
        # so the 1-arg function sits before the 3-arg one
        # in SourceVersionState.gd.
        self.assertLess(
            version_state.index('static func source_version_is_at_least_string_state('),
            version_state.index('static func source_version_is_at_least_state('),
        )
        proof = IS_AT_LEAST_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_version_is_at_least_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08VersionIsAtLeastStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_VERSION_IS_AT_LEAST_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
VERSION_STATE = ROOT / 'godot-mindustry/src/game/SourceVersionState.gd'
BUILD_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07VersionBuildStringProof.gd'

PROOF_KEYS = [
    'build_string_custom_for_negative_build',
    'build_string_zero_build_is_zero',
    'build_string_revision_zero_no_suffix',
    'build_string_revision_suffix',
    'build_string_negative_revision',
    'build_string_no_padding',
    'build_string_large_values',
    'build_string_returns_one_key_envelope',
]


class C07VersionBuildStringTests(unittest.TestCase):
    def test_c07_version_build_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2549']['godot_owner'], 'SourceVersionState.source_version_build_string_state')
        # Version.buildString() (Version.java:76-78)
        # is a pure function: build < 0 -> "custom",
        # otherwise build + (revision == 0 ? "" : "." +
        # revision) with Java int-to-string concat, no
        # padding. The build/revision are the Version
        # static fields, passed here as parameters (the
        # same shape as isAtLeast N2548, whose build and
        # revision are method parameters). The whole
        # Version class was untouched before N2548, and
        # buildString itself is 0-hit in the ledger
        # (exact_exprs and java_method), so this slice is
        # CLEAN -- no twin-register.
        self.assertEqual(
            ledger['N2549']['java_method'],
            'Version.buildString()',
        )
        self.assertEqual(
            ledger['N2549']['source_symbols'],
            [
                'source_version_build_string_state_input.build',
                'source_version_build_string_state_input.revision',
                'source_version_build_string_state_result.build_string',
            ],
        )
        for name in ledger['N2549']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/Version.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceVersionState.source_version_build_string_state'))
        self.assertEqual(ledger['N2549']['runtime_proof'], '/root/C07VersionBuildStringProof')
        self.assertEqual(
            ledger['N2549']['tests'],
            [
                'test_c07_version_build_string_registration',
                'test_all_c07_version_build_string_input_evidence_is_exact',
                'test_version_build_string_state',
                'test_reference_graph_and_actual_c07_version_build_string',
            ],
        )
        self.assertTrue(ledger['N2549']['deferred_exprs'])

    def test_all_c07_version_build_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2549']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceVersionState.source_version_build_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Version.java').read_text(encoding='utf-8')
        for expr in ledger['N2549']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_version_build_string_state(self):
        version_state = VERSION_STATE.read_text(encoding='utf-8')
        # Version.buildString() (Version.java:76-78):
        # build < 0 -> "custom" (ANY negative, unlike
        # combined() N2550 which checks build == -1
        # exactly); otherwise build + (revision == 0 ?
        # "" : "." + revision) with Java int-to-string
        # concat, no padding. build = 0 -> "0", NOT
        # custom. The proof drives the function with
        # synthetic build/revision pairs (no live game
        # state): every negative build, build 0, the
        # revision-0 no-suffix branch, the suffix branch
        # (including a negative revision, which still
        # takes the suffix branch), no-padding concat,
        # and int32-max values.
        self.assertIn('static func source_version_build_string_state(build: int, revision: int) -> Dictionary:', version_state)
        self.assertIn('return {"build_string": "custom"}', version_state)
        self.assertIn('return {"build_string": str(build) + ("" if revision == 0 else "." + str(revision))}', version_state)
        # Java order: buildString (Version.java:76) comes
        # after isAtLeast (Version.java:64) and before
        # combined (Version.java:81), pinned by assertLess.
        self.assertLess(
            version_state.index('static func source_version_is_at_least_state('),
            version_state.index('static func source_version_build_string_state('),
        )
        proof = BUILD_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_version_build_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07VersionBuildStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_VERSION_BUILD_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

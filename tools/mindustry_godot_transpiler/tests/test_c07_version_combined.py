import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
VERSION_STATE = ROOT / 'godot-mindustry/src/game/SourceVersionState.gd'
COMBINED_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07VersionCombinedProof.gd'

PROOF_KEYS = [
    'combined_custom_for_minus_one_build',
    'combined_minus_two_takes_long_branch',
    'combined_official_uses_modifier',
    'combined_non_official_uses_type',
    'combined_revision_zero_no_suffix',
    'combined_revision_suffix',
    'combined_commit_hash_suffix',
    'combined_returns_one_key_envelope',
]


class C07VersionCombinedTests(unittest.TestCase):
    def test_c07_version_combined_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2550']['godot_owner'], 'SourceVersionState.source_version_combined_state')
        # Version.combined() (Version.java:81-86)
        # is a pure function: build == -1 -> "custom
        # build"; otherwise (type.equals("official") ?
        # modifier : type) + " build " + build +
        # (revision == 0 ? "" : "." + revision) +
        # (commitHash.equals("unknown") ? "" :
        # " (" + commitHash + ")") with Java
        # int-to-string concat, no padding. The
        # type/modifier/build/revision/commitHash are
        # the Version static fields, passed here as
        # parameters (the same shape as isAtLeast N2548
        # and buildString N2549). combined itself is
        # 0-hit in the ledger (exact_exprs and
        # java_method), so this slice is CLEAN -- no
        # twin-register.
        self.assertEqual(
            ledger['N2550']['java_method'],
            'Version.combined()',
        )
        self.assertEqual(
            ledger['N2550']['source_symbols'],
            [
                'source_version_combined_state_input.type',
                'source_version_combined_state_input.modifier',
                'source_version_combined_state_input.build',
                'source_version_combined_state_input.revision',
                'source_version_combined_state_input.commit_hash',
                'source_version_combined_state_result.combined',
            ],
        )
        for name in ledger['N2550']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/Version.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceVersionState.source_version_combined_state'))
        self.assertEqual(ledger['N2550']['runtime_proof'], '/root/C07VersionCombinedProof')
        self.assertEqual(
            ledger['N2550']['tests'],
            [
                'test_c07_version_combined_registration',
                'test_all_c07_version_combined_input_evidence_is_exact',
                'test_version_combined_state',
                'test_reference_graph_and_actual_c07_version_combined',
            ],
        )
        self.assertTrue(ledger['N2550']['deferred_exprs'])

    def test_all_c07_version_combined_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2550']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceVersionState.source_version_combined_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Version.java').read_text(encoding='utf-8')
        for expr in ledger['N2550']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_version_combined_state(self):
        version_state = VERSION_STATE.read_text(encoding='utf-8')
        # Version.combined() (Version.java:81-86):
        # build == -1 (EXACTLY) -> "custom build";
        # otherwise (type.equals("official") ? modifier
        # : type) + " build " + build + (revision == 0
        # ? "" : "." + revision) + (commitHash.equals
        # ("unknown") ? "" : " (" + commitHash + ")").
        # build -2 takes the LONG branch (unlike
        # buildString N2549, which checks build < 0).
        # The proof drives the function with synthetic
        # field tuples (no live game state) and pins
        # every branch.
        self.assertIn('static func source_version_combined_state(type: String, modifier: String, build: int, revision: int, commit_hash: String) -> Dictionary:', version_state)
        self.assertIn('return {"combined": "custom build"}', version_state)
        self.assertIn('return {"combined": label + " build " + str(build) + ("" if revision == 0 else "." + str(revision)) + ("" if commit_hash == "unknown" else " (" + commit_hash + ")")}', version_state)
        # Java order: combined (Version.java:81) comes
        # after buildString (Version.java:76), pinned by
        # assertLess.
        self.assertLess(
            version_state.index('static func source_version_build_string_state('),
            version_state.index('static func source_version_combined_state('),
        )
        proof = COMBINED_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_version_combined(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07VersionCombinedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_VERSION_COMBINED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

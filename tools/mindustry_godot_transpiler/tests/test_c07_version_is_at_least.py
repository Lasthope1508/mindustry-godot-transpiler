import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
VERSION_STATE = ROOT / 'godot-mindustry/src/game/SourceVersionState.gd'
IS_AT_LEAST_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07VersionIsAtLeastProof.gd'

PROOF_KEYS = [
    'is_at_least_guard_build_non_positive',
    'is_at_least_null_or_empty_string',
    'is_at_least_dotted_branch',
    'is_at_least_first_dot_only',
    'is_at_least_no_dot_branch',
    'is_at_least_parse_int_arc_semantics',
    'is_at_least_revision_comparison',
    'is_at_least_returns_one_key_envelope',
]


class C07VersionIsAtLeastTests(unittest.TestCase):
    def test_c07_version_is_at_least_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2548']['godot_owner'], 'SourceVersionState.source_version_is_at_least_state')
        # Version.isAtLeast(int, int, String) (Version.java:64-74)
        # is a pure function: if(build <= 0 || str == null ||
        # str.isEmpty()) return true; otherwise split str at
        # the FIRST '.' and compare build/revision against
        # the parsed major/minor with arc
        # Strings.parseInt(String, int) semantics (arc
        # Strings.java:506-560: leading +/- accepted, any
        # non-digit -> default, empty/sign-alone -> default,
        # int32 overflow -> default). The no-dot branch
        # compares build >= parse(str); the dotted branch
        # returns build > major || (build == major &&
        # revision >= minor). The whole Version class had
        # never been touched by any slice before this one
        # (substring `Version.` in every java_method of the
        # ledger = 0-hit), so this slice is CLEAN -- no
        # twin-register.
        self.assertEqual(
            ledger['N2548']['java_method'],
            'Version.isAtLeast(int, int, String)',
        )
        self.assertEqual(
            ledger['N2548']['source_symbols'],
            [
                'source_version_is_at_least_state_input.build',
                'source_version_is_at_least_state_input.revision',
                'source_version_is_at_least_state_input.version_string',
                'source_version_is_at_least_state_result.is_at_least',
            ],
        )
        for name in ledger['N2548']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/Version.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceVersionState.source_version_is_at_least_state'))
        self.assertEqual(ledger['N2548']['runtime_proof'], '/root/C07VersionIsAtLeastProof')
        self.assertEqual(
            ledger['N2548']['tests'],
            [
                'test_c07_version_is_at_least_registration',
                'test_all_c07_version_is_at_least_input_evidence_is_exact',
                'test_version_is_at_least_state',
                'test_reference_graph_and_actual_c07_version_is_at_least',
            ],
        )
        self.assertTrue(ledger['N2548']['deferred_exprs'])

    def test_all_c07_version_is_at_least_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2548']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceVersionState.source_version_is_at_least_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Version.java').read_text(encoding='utf-8')
        for expr in ledger['N2548']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_version_is_at_least_state(self):
        version_state = VERSION_STATE.read_text(encoding='utf-8')
        # Version.isAtLeast(int, int, String)
        # (Version.java:64-74): the guard build <= 0 || str
        # == null || str.isEmpty() returns true before any
        # parse; the dotted branch splits at the FIRST '.'
        # (indexOf) and compares build > major || (build ==
        # major && revision >= minor); the no-dot branch
        # compares build >= parse(str). The parse itself is
        # arc Strings.parseInt (Strings.java:506-560),
        # reproduced by the local helper
        # _strings_parse_int -- NOT a precomputed input,
        # because parsing IS the core logic of this method
        # (precedent: _java_float_string N2492,
        # _float32_bits N2496). The proof drives the
        # function with a synthetic version string (no live
        # game state): the non-positive guard, null/empty
        # strings, both branches, the first-dot rule, the
        # arc parse semantics (leading +, leading space,
        # overflow, non-digit), and the revision comparison.
        self.assertIn('static func source_version_is_at_least_state(build: int, revision: int, version_string) -> Dictionary:', version_state)
        self.assertIn('static func _strings_parse_int(value: String, default_value: int) -> int:', version_state)
        self.assertIn('return {"is_at_least": true}', version_state)
        self.assertIn('return {"is_at_least": build > major or (build == major and revision >= minor)}', version_state)
        self.assertIn('return {"is_at_least": build >= _strings_parse_int(version_string, 0)}', version_state)
        # This is the first function in the new file
        # SourceVersionState.gd (opened by N2548); the later
        # Version slots (buildString N2549, combined N2550)
        # are inserted after it in Java order (Version.java
        # 76 and 81 follow 64), pinned by assertLess once
        # the group is complete.
        self.assertLess(
            version_state.index('static func _strings_parse_int('),
            version_state.index('static func source_version_is_at_least_state('),
        )
        proof = IS_AT_LEAST_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_version_is_at_least(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07VersionIsAtLeastProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_VERSION_IS_AT_LEAST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

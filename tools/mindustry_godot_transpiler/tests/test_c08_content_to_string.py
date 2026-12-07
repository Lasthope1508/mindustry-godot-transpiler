import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
TO_STRING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentToStringProof.gd'

PROOF_KEYS = [
    'content_to_string_item',
    'content_to_string_block_zero',
    'content_to_string_no_prefix',
    'content_to_string_hash_separator',
    'content_to_string_large_id',
    'content_to_string_returns_one_key_envelope',
    'content_to_string_value_is_string',
    'content_to_string_weather',
]

EXPECTED_EXPRS = [
    '    public String toString(){',
    '        return getContentType().name() + "#" + id;',
    'public abstract class Content implements Comparable<Content>{',
]


class C08ContentToStringTests(unittest.TestCase):
    def test_c08_content_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Content.toString() (Content.java:74-76)
        # is the fourth of the five bundled methods
        # of N2607 (C8-26 SLOT-A2, Tier A -- the
        # ContentLoader + Content leftovers):
        #     public String toString(){
        #         return getContentType().name() + "#" + id;
        #     }
        # on `public abstract class Content
        # implements Comparable<Content>`
        # (Content.java:12). The frame carries the
        # enum type name (WITHOUT the ContentType.
        # prefix -- Enum.name() returns the bare
        # constant name) and the short id as a real
        # int. The decl `public String toString(){`
        # is shared with 11 other slices -- decl-share,
        # NOT a twin (the decl+return pair is empty,
        # the N2493 precedent). The N2607 ledger
        # entry is shared by all five bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N2585/N2599).
        self.assertIn(
            'Content.toString()',
            ledger['N2607']['java_method'],
        )
        self.assertIn(
            'source_content_to_string_state_input.content_type_name',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_content_to_string_state_input.id',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_content_to_string_state_result.to_string',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_content_to_string_state',
            ledger['N2607']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentToStringProof',
            ledger['N2607']['runtime_proof'],
        )
        for name in [
            'test_c08_content_to_string_registration',
            'test_all_c08_content_to_string_input_evidence_is_exact',
            'test_content_to_string_state',
            'test_reference_graph_and_actual_c08_content_to_string',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2607']['tests'])
        for symbol_name in [
            'source_content_to_string_state_input.content_type_name',
            'source_content_to_string_state_input.id',
            'source_content_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/ctype/Content.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_to_string_state'))
        self.assertTrue(ledger['N2607']['deferred_exprs'])

    def test_all_c08_content_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in [
            'source_content_to_string_state_input.content_type_name',
            'source_content_to_string_state_input.id',
            'source_content_to_string_state_result.to_string',
        ]:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/Content.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_to_string_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Content.toString() (Content.java:74-76):
        # `return getContentType().name() + "#" +
        # id;` -- the enum name is the bare
        # constant name (no ContentType. prefix)
        # and the short id prints as a plain int
        # (Java promotes short to int; GD int is
        # 64-bit, no wrap).
        self.assertIn('static func source_content_to_string_state(content_type_name: String, id: int) -> Dictionary:', registry_state)
        self.assertIn('return {"to_string": content_type_name + "#" + str(id)}', registry_state)
        # The base-class toString lives right before
        # the N2584 toString family (Item.toString
        # overrides it), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_to_string_state('),
            registry_state.index('static func source_item_to_string_state('),
        )
        proof = TO_STRING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

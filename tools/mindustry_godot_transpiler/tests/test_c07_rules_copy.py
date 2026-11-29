import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RULES_STATE = ROOT / 'godot-mindustry/src/game/SourceRulesRuntimeState.gd'
COPY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07RulesCopyProof.gd'

PROOF_KEYS = [
    'copy_returns_one_key_envelope',
    'copy_preserves_all_keys',
    'copy_top_level_independent',
    'copy_nested_dict_independent',
    'copy_nested_array_independent',
    'copy_empty_rules_state',
    'copy_content_name_strings_passthrough',
    'copy_input_not_mutated',
]


class C07RulesCopyTests(unittest.TestCase):
    def test_c07_rules_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2505']['godot_owner'], 'SourceRulesRuntimeState.source_rules_copy_state')
        # Rules.copy() (Rules.java:244-246) is a JSON round-trip
        # deep copy: `return JsonIO.copy(this);`, where
        # JsonIO.copy(T) = read(object.getClass(),
        # write(object)) (JsonIO.java:75-77). Frame B (main
        # thread decided 2026-11-29): the copy is a
        # frame-agnostic deep duplicate of the open rules_state
        # dict (the N2098 open-dict model) -- `duplicate(true)`.
        # No canonical full-Rules frame exists in SSOT (Rules
        # has 113 top-level fields; each Rules slice uses its
        # own minimal rules_state shape), so no shape is
        # invented: every key present is copied deeply, every
        # key absent stays absent (in the open-dict model
        # "absent" IS the Java default, because every consumer
        # reads with `.get(key, java_default)`). The round-trip
        # drops no top-level Rules field (Rules declares no
        # transient field) but drops transient fields INSIDE
        # nested objects (MapObjectives parents/children/
        # editorX/Y/depFinished/arrayIndex/fetchedText/
        # fetchedRegion) and changes the representation of
        # content refs (Sector -> "planet-id", Color -> hex
        # string, Team -> id, ItemStack -> {"item", "amount"})
        # -- both already hold in the input frame, which
        # arrives pre-serialized; copy passes them through
        # verbatim. TeamRules custom write emits only
        # non-null entries by team id, so a sparse "teams"
        # dict stays sparse.
        self.assertEqual(
            ledger['N2505']['java_method'],
            'Rules.copy()',
        )
        self.assertEqual(
            ledger['N2505']['source_symbols'],
            [
                'source_rules_copy_state_input.rules_state',
                'source_rules_copy_state_result.copy',
            ],
        )
        for name in ledger['N2505']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/Rules.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_rules_copy_state'))
        self.assertEqual(ledger['N2505']['runtime_proof'], '/root/C07RulesCopyProof')
        self.assertEqual(
            ledger['N2505']['tests'],
            [
                'test_c07_rules_copy_registration',
                'test_all_c07_rules_copy_input_evidence_is_exact',
                'test_rules_copy_state',
                'test_reference_graph_and_actual_c07_rules_copy',
            ],
        )
        self.assertTrue(ledger['N2505']['deferred_exprs'])

    def test_all_c07_rules_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2505']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRulesRuntimeState.source_rules_copy_state'))
        slice_sources = {
            'core/src/mindustry/game/Rules.java',
            'core/src/mindustry/io/JsonIO.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2505']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_rules_copy_state(self):
        rules_state = RULES_STATE.read_text(encoding='utf-8')
        # Rules.copy() (Rules.java:244-246) returns
        # JsonIO.copy(this) -- a JSON round-trip deep copy
        # (JsonIO.java:75-77). Frame B: GD returns the input
        # rules_state deep-duplicated (duplicate(true)) in the
        # one-key envelope {"copy": ...}; the input dict is
        # never mutated. The proof drives the copy with a rich
        # rules state (mode flags, env, multipliers, nested
        # teams dict, spawns array, content-name strings) and
        # pins: the envelope has exactly one key, the copy is
        # deep-equal to the original, top-level scalars and
        # nested dicts/arrays in the copy are independent of
        # the original, an empty rules state copies to an
        # empty dict, content refs pass through as name
        # strings, and the input itself is untouched.
        self.assertIn('static func source_rules_copy_state(rules_state: Dictionary) -> Dictionary:', rules_state)
        self.assertIn('return {"copy": rules_state.duplicate(true)}', rules_state)
        # Function order follows Java order: copy()
        # (Rules.java:244-246) comes before mode()
        # (Rules.java:248-261), so source_rules_copy_state
        # sits before source_rules_mode_state in this file.
        self.assertLess(
            rules_state.index('static func source_rules_copy_state('),
            rules_state.index('static func source_rules_mode_state('),
        )
        # The proof drives the copy with synthetic rules
        # states (no live tick, no game state, no Json
        # object): a rich state copies deep-equal and
        # independent at every level, an empty state copies
        # to empty, and the input is never mutated.
        proof = COPY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_rules_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07RulesCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_RULES_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

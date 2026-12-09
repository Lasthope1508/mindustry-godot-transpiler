import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapExtraTagsProof.gd'

PROOF_KEYS = ['extra_tags_attack', 'extra_tags_survival', 'extra_tags_one_key_envelope', 'extra_tags_result_is_array', 'extra_tags_single_element', 'extra_tags_attack_is_string', 'extra_tags_deterministic', 'extra_tags_stateless_across_calls']

EXPECTED_EXPRS = ['    public Seq<String> extraTags(){', '        Gamemode mode = Gamemode.attack.valid(this) ? Gamemode.attack : Gamemode.survival;', '        return Seq.with(mode.name());', 'public class Map implements Comparable<Map>, Publishable{']


class C08MapExtraTagsTests(unittest.TestCase):
    def test_c08_map_extra_tags_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.extraTags() (maps/Map.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'Map.extraTags()',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_map_extra_tags_state_input.attack_valid', 'source_map_extra_tags_state_result.tags']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceMapState.source_map_extra_tags_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapExtraTagsProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_map_extra_tags_registration', 'test_all_c08_map_extra_tags_input_evidence_is_exact', 'test_map_extra_tags_state', 'test_reference_graph_and_actual_c08_map_extra_tags']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_map_extra_tags_state_input.attack_valid', 'source_map_extra_tags_state_result.tags']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_extra_tags_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_map_extra_tags_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_extra_tags_state_input.attack_valid', 'source_map_extra_tags_state_result.tags']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_extra_tags_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_extra_tags_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # Map.extraTags() (maps/Map.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_map_extra_tags_state(attack_valid: bool) -> Dictionary:', state_text)
        self.assertIn('return {"tags": ["attack"] if attack_valid else ["survival"]}', state_text)
        self.assertLess(state_text.index('static func source_map_preview_file_state'), state_text.index('static func source_map_extra_tags_state'))
        self.assertLess(state_text.index('static func source_map_extra_tags_state'), state_text.index('static func source_map_cache_file_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_extra_tags(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapExtraTagsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_EXTRA_TAGS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

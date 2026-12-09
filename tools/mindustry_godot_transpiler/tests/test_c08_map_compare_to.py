import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapCompareToProof.gd'

PROOF_KEYS = ['compare_workshop_first', 'compare_custom_second', 'compare_pvp_third', 'compare_name_magnitude', 'compare_equal_is_zero', 'compare_is_int', 'compare_returns_one_key_envelope', 'compare_deterministic']

EXPECTED_EXPRS = ['    public int compareTo(Map map){', '        int work = -Boolean.compare(workshop, map.workshop);', '        if(work != 0) return work;', '        int type = -Boolean.compare(custom, map.custom);', '        if(type != 0) return type;', '        int modes = Boolean.compare(Gamemode.pvp.valid(this), Gamemode.pvp.valid(map));', '        if(modes != 0) return modes;', '        return Strings.stripColors(name()).compareTo(Strings.stripColors(map.name()));', 'public class Map implements Comparable<Map>, Publishable{']


class C08MapCompareToTests(unittest.TestCase):
    def test_c08_map_compare_to_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.compareTo(Map) (Map.java:235-243) is one
        # of the six bundled maps/type compute methods
        # of N2656 (batch C8-36 SLOT-B5, Tier B,
        # MIRROR). Frame: the three Boolean.compare
        # stages on precomputed bools, then the
        # precomputed stripColors-compare int -- Java
        # String.compareTo is magnitude, GD
        # String.compare_to is sign-only, so the frame
        # takes the precomputed compare int and GD never
        # calls compare_to on the raw strings. Depends
        # on ShuffleMode.valid (A2, N2651) + stripColors
        # (N2626).
        self.assertIn(
            'Map.compareTo(Map)',
            ledger['N2656']['java_method'],
        )
        for symbol_name in ['source_map_compare_to_state_input.workshop', 'source_map_compare_to_state_input.other_workshop', 'source_map_compare_to_state_input.custom', 'source_map_compare_to_state_input.other_custom', 'source_map_compare_to_state_input.pvp_valid', 'source_map_compare_to_state_input.other_pvp_valid', 'source_map_compare_to_state_input.stripped_name_compare', 'source_map_compare_to_state_result.compare']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2656']['source_symbols'],
                )
        self.assertIn(
            'SourceMapState.source_map_compare_to_state',
            ledger['N2656']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapCompareToProof',
            ledger['N2656']['runtime_proof'],
        )
        for name in ['test_c08_map_compare_to_registration', 'test_all_c08_map_compare_to_input_evidence_is_exact', 'test_map_compare_to_state', 'test_reference_graph_and_actual_c08_map_compare_to']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2656']['tests'])
        for symbol_name in ['source_map_compare_to_state_input.workshop', 'source_map_compare_to_state_input.other_workshop', 'source_map_compare_to_state_input.custom', 'source_map_compare_to_state_input.other_custom', 'source_map_compare_to_state_input.pvp_valid', 'source_map_compare_to_state_input.other_pvp_valid', 'source_map_compare_to_state_input.stripped_name_compare', 'source_map_compare_to_state_result.compare']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_compare_to_state'))
        self.assertTrue(ledger['N2656']['deferred_exprs'])

    def test_all_c08_map_compare_to_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_compare_to_state_input.workshop', 'source_map_compare_to_state_input.other_workshop', 'source_map_compare_to_state_input.custom', 'source_map_compare_to_state_input.other_custom', 'source_map_compare_to_state_input.pvp_valid', 'source_map_compare_to_state_input.other_pvp_valid', 'source_map_compare_to_state_input.stripped_name_compare', 'source_map_compare_to_state_result.compare']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_compare_to_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2656']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_compare_to_state(self):
        map_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.compareTo(Map) (Map.java:235-243): the
        # three-stage Boolean.compare chain (workshop
        # negated, custom negated, pvp valid) then the
        # precomputed stripColors name compare. Fifth
        # of the six N2656 bundled methods (Java 235),
        # after extraTags (Java 220) in Java order.
        for line in ['static func source_map_compare_to_state(workshop: bool, other_workshop: bool, custom: bool, other_custom: bool, pvp_valid: bool, other_pvp_valid: bool, stripped_name_compare: int) -> Dictionary:', 'var work: int = -_bool_compare(workshop, other_workshop)', 'return {"compare": stripped_name_compare}']:
            with self.subTest(line=line):
                self.assertIn(line, map_state)
        # Placement: compareTo sits after extraTags and
        # before toString (cacheFile keeps its existing
        # spot between them -- it is out of Java order
        # since N2595 and no test pins it here).
        self.assertLess(
            map_state.index('static func source_map_extra_tags_state('),
            map_state.index('static func source_map_compare_to_state('),
        )
        self.assertLess(
            map_state.index('static func source_map_compare_to_state('),
            map_state.index('static func source_map_to_string_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_compare_to(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapCompareToProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_COMPARE_TO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

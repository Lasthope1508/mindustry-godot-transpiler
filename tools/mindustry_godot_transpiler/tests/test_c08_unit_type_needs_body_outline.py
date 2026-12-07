import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
NEEDS_BODY_OUTLINE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeNeedsBodyOutlineProof.gd'

PROOF_KEYS = [
    'needs_body_outline_true_is_true',
    'needs_body_outline_false_is_false',
    'needs_body_outline_returns_one_key_envelope',
    'needs_body_outline_returns_bool_not_int',
    'needs_body_outline_true_not_int_one',
    'needs_body_outline_deterministic',
    'needs_body_outline_stateless_across_calls',
    'needs_body_outline_result_has_needs_body_outline_key',
]

EXPECTED_EXPRS = [
    '    public boolean needsBodyOutline(){',
    '        return alwaysCreateOutline;',
    'public class UnitType extends UnlockableContent implements Senseable{',
]

INPUT_SYMBOLS = [
    'source_unit_type_needs_body_outline_state_input.always_create_outline',
    'source_unit_type_needs_body_outline_state_result.needs_body_outline',
]


class C08UnitTypeNeedsBodyOutlineTests(unittest.TestCase):
    def test_c08_unit_type_needs_body_outline_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnitType.needsBodyOutline()
        # (UnitType.java:1217-1219) is the seventh of
        # the eight bundled methods of N2608 (C8-26
        # SLOT-A3, Tier A -- the whole Planet/Sector/
        # UnitType leftovers bundle into one slice
        # number: same GD home, same frame; N2608
        # ports getStartSector + getLightNormal
        # + getLight + getSize + toString + project
        # + needsBodyOutline + shieldColor):
        #     public boolean needsBodyOutline(){
        #         return alwaysCreateOutline;
        #     }
        # on `public class UnitType extends
        # UnlockableContent implements Senseable`
        # (UnitType.java:43). One input symbol
        # (always_create_outline, the field value,
        # UnitType.java:256, precomputed as a bool)
        # + one result symbol (needs_body_outline).
        # The N2608 ledger entry is shared by all
        # eight bundled methods, so this test asserts
        # its own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605).
        self.assertIn(
            'UnitType.needsBodyOutline()',
            ledger['N2608']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2608']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_unit_type_needs_body_outline_state',
            ledger['N2608']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnitTypeNeedsBodyOutlineProof',
            ledger['N2608']['runtime_proof'],
        )
        for name in [
            'test_c08_unit_type_needs_body_outline_registration',
            'test_all_c08_unit_type_needs_body_outline_input_evidence_is_exact',
            'test_unit_type_needs_body_outline_state',
            'test_reference_graph_and_actual_c08_unit_type_needs_body_outline',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2608']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_type_needs_body_outline_state'))
        self.assertTrue(ledger['N2608']['deferred_exprs'])

    def test_all_c08_unit_type_needs_body_outline_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_type_needs_body_outline_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2608']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_needs_body_outline_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # UnitType.needsBodyOutline()
        # (UnitType.java:1217-1219) returns the
        # alwaysCreateOutline field directly
        # (UnitType.java:256): the frame carries the
        # precomputed bool, and the GD function is
        # the identity on it. This slice ports ONLY
        # needsBodyOutline of the bundle here: it
        # does NOT touch project()
        # (Sector.java:299-302, the sixth N2608
        # method) or shieldColor()
        # (UnitType.java:1597-1599, the eighth).
        self.assertIn('static func source_unit_type_needs_body_outline_state(always_create_outline: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"needs_body_outline": always_create_outline}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: needsBodyOutline (Java 1217)
        # sits after project (Java 299) and before
        # shieldColor (Java 1597) in the bundle tail.
        self.assertLess(
            registry_state.index('static func source_sector_rect_project_state('),
            registry_state.index('static func source_unit_type_needs_body_outline_state('),
        )
        self.assertLess(
            registry_state.index('static func source_unit_type_needs_body_outline_state('),
            registry_state.index('static func source_unit_type_shield_color_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): true stays true, false stays
        # false, the value is a real bool (not int
        # 1), and repeated calls agree.
        proof = NEEDS_BODY_OUTLINE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_needs_body_outline(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeNeedsBodyOutlineProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_NEEDS_BODY_OUTLINE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

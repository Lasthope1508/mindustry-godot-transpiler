import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
SHIELD_COLOR_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeShieldColorProof.gd'

PROOF_KEYS = [
    'shield_color_present_returns_shield_color',
    'shield_color_absent_returns_team_color',
    'shield_color_absent_ignores_dummy',
    'shield_color_returns_one_key_envelope',
    'shield_color_returns_color',
    'shield_color_deterministic',
    'shield_color_stateless_across_calls',
    'shield_color_result_has_shield_color_key',
]

EXPECTED_EXPRS = [
    '    public Color shieldColor(Unit unit){',
    '        return shieldColor == null ? unit.team.color : shieldColor;',
    'public class UnitType extends UnlockableContent implements Senseable{',
]

INPUT_SYMBOLS = [
    'source_unit_type_shield_color_state_input.shield_color_present',
    'source_unit_type_shield_color_state_input.shield_color',
    'source_unit_type_shield_color_state_input.team_color',
    'source_unit_type_shield_color_state_result.shield_color',
]


class C08UnitTypeShieldColorTests(unittest.TestCase):
    def test_c08_unit_type_shield_color_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnitType.shieldColor(Unit)
        # (UnitType.java:1597-1599) is the eighth of
        # the eight bundled methods of N2608 (C8-26
        # SLOT-A3, Tier A -- the whole Planet/Sector/
        # UnitType leftovers bundle into one slice
        # number: same GD home, same frame; N2608
        # ports getStartSector + getLightNormal
        # + getLight + getSize + toString + project
        # + needsBodyOutline + shieldColor):
        #     public Color shieldColor(Unit unit){
        #         return shieldColor == null ? unit.team.color : shieldColor;
        #     }
        # on `public class UnitType extends
        # UnlockableContent implements Senseable`
        # (UnitType.java:43). Three input symbols
        # (shield_color_present, the presence of
        # the @Nullable shieldColor field,
        # UnitType.java:297; shield_color, the
        # field value; team_color, the unit team
        # color -- all precomputed Colors, Variant
        # in the schema, the N2587 barColor
        # precedent) + one result symbol
        # (shield_color). The N2608 ledger entry is
        # shared by all eight bundled methods, so
        # this test asserts its own method/symbols/
        # proof are present in the combined entry
        # (combined java_method, godot_owner and
        # runtime_proof use the "; " separator
        # precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605).
        self.assertIn(
            'UnitType.shieldColor(Unit)',
            ledger['N2608']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2608']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_unit_type_shield_color_state',
            ledger['N2608']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnitTypeShieldColorProof',
            ledger['N2608']['runtime_proof'],
        )
        for name in [
            'test_c08_unit_type_shield_color_registration',
            'test_all_c08_unit_type_shield_color_input_evidence_is_exact',
            'test_unit_type_shield_color_state',
            'test_reference_graph_and_actual_c08_unit_type_shield_color',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2608']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_type_shield_color_state'))
        self.assertTrue(ledger['N2608']['deferred_exprs'])

    def test_all_c08_unit_type_shield_color_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_type_shield_color_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2608']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_shield_color_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # UnitType.shieldColor(Unit)
        # (UnitType.java:1597-1599) returns the
        # shieldColor field when set, else the unit
        # team color: the frame carries the
        # precomputed presence bool and both Colors
        # -- never the live UnitType or Unit. This
        # slice ports ONLY shieldColor of the bundle
        # here: it does NOT touch needsBodyOutline()
        # (UnitType.java:1217-1219, the seventh N2608
        # method).
        self.assertIn('static func source_unit_type_shield_color_state(shield_color_present: bool, shield_color: Color, team_color: Color) -> Dictionary:', registry_state)
        self.assertIn('return {"shield_color": shield_color if shield_color_present else team_color}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: shieldColor (Java 1597) sits
        # after needsBodyOutline (Java 1217) and
        # before the Liquid family
        # (source_liquid_can_extinguish_state, N2587).
        self.assertLess(
            registry_state.index('static func source_unit_type_needs_body_outline_state('),
            registry_state.index('static func source_unit_type_shield_color_state('),
        )
        self.assertLess(
            registry_state.index('static func source_unit_type_shield_color_state('),
            registry_state.index('static func source_liquid_can_extinguish_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): a present shield color wins, an
        # absent one falls back to the team color
        # even when the dummy shield color differs,
        # and repeated calls agree.
        proof = SHIELD_COLOR_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_shield_color(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeShieldColorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_SHIELD_COLOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

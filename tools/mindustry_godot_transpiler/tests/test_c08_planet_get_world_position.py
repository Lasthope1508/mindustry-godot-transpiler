import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetWorldPositionProof.gd'

PROOF_KEYS = ['world_position_empty_chain', 'world_position_single_no_parent', 'world_position_two_step_sum', 'world_position_zero_radius_skipped', 'world_position_angle_180_negative', 'world_position_returns_one_key_envelope', 'world_position_deterministic', 'world_position_stateless_across_calls']

EXPECTED_EXPRS = ['    public Vec3 getWorldPosition(Vec3 in){', '        in.setZero();', '        for(Planet current = this; current != null; current = current.parent){', '            current.addParentOffset(in);', '        return in;', 'public class Planet extends UnlockableContent{']


class C08PlanetGetWorldPositionTests(unittest.TestCase):
    def test_c08_planet_get_world_position_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planet.getWorldPosition(Vec3)
        # (Planet.java:377-382) is one of the six
        # bundled planet/sector compute methods of
        # N2657 (batch C8-36 SLOT-B6, Tier B,
        # MIRROR). Frame: the parent chain is
        # precomputed as an Array of step dicts
        # (parent_present, orbit_radius,
        # orbit_angle), this planet first; GD zeroes
        # the accumulator and applies the same
        # addParentOffset trig per step (same slice).
        self.assertIn(
            'Planet.getWorldPosition(Vec3)',
            ledger['N2657']['java_method'],
        )
        for symbol_name in ['source_planet_get_world_position_state_input.chain', 'source_planet_get_world_position_state_result.world_position']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2657']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planet_get_world_position_state',
            ledger['N2657']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetGetWorldPositionProof',
            ledger['N2657']['runtime_proof'],
        )
        for name in ['test_c08_planet_get_world_position_registration', 'test_all_c08_planet_get_world_position_input_evidence_is_exact', 'test_planet_get_world_position_state', 'test_reference_graph_and_actual_c08_planet_get_world_position']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2657']['tests'])
        for symbol_name in ['source_planet_get_world_position_state_input.chain', 'source_planet_get_world_position_state_result.world_position']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_world_position_state'))
        self.assertTrue(ledger['N2657']['deferred_exprs'])

    def test_all_c08_planet_get_world_position_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_planet_get_world_position_state_input.chain', 'source_planet_get_world_position_state_result.world_position']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_world_position_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2657']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_world_position_state(self):
        content_registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # Planet.getWorldPosition(Vec3)
        # (Planet.java:377-382): zero the vector,
        # then walk the parent chain applying each
        # planet's addParentOffset. After
        # addParentOffset (Java 366) and before
        # getSector (Java 494) in Java order.
        for line in ['static func source_planet_get_world_position_state(chain: Array) -> Dictionary:', 'return {"world_position": result}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: getWorldPosition sits after
        # addParentOffset and before getSector.
        self.assertLess(
            content_registry_state.index('static func source_planet_add_parent_offset_state('),
            content_registry_state.index('static func source_planet_get_world_position_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_planet_get_world_position_state('),
            content_registry_state.index('static func source_planet_get_sector_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_world_position(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetWorldPositionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_WORLD_POSITION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

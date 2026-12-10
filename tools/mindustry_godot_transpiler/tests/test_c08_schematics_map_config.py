import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCHEMATIC_STATE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsMapConfigProof.gd'

PROOF_KEYS = ['map_item_branch', 'map_liquid_branch', 'map_point_positive', 'map_point_negative', 'map_light_branch', 'map_null_branch', 'map_returns_one_key_envelope', 'map_deterministic']

EXPECTED_EXPRS = ['    private static Object mapConfig(Block block, int value, int position){', '        if(block instanceof Sorter || block instanceof Unloader || block instanceof ItemSource) return content.item(value);', '        if(block instanceof LiquidSource) return content.liquid(value);', '        if(block instanceof MassDriver || block instanceof ItemBridge) return Point2.unpack(value).sub(Point2.x(position), Point2.y(position));', '        if(block instanceof LightBlock) return value;', '        return null;', 'public class Schematics implements Loadable{']


class C08SchematicsMapConfigTests(unittest.TestCase):
    def test_c08_schematics_map_config_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Schematics.mapConfig(Block, int, int)
        # (Schematics.java:672-679) is one of the
        # six bundled game/objectives methods of
        # N2658 (batch C8-36 SLOT-B7, Tier B,
        # canonical-only). Private static dispatch;
        # frame takes block-kind + resolved content
        # name precomputed. Point2.unpack is
        # unsigned-shift + short cast (arc
        # Point2.java:35-36); GD replicates it with
        # an explicit 16-bit signed conversion.
        self.assertIn(
            'Schematics.mapConfig(Block, int, int)',
            ledger['N2658']['java_method'],
        )
        for symbol_name in ['source_schematics_map_config_state_input.block_kind', 'source_schematics_map_config_state_input.value', 'source_schematics_map_config_state_input.position', 'source_schematics_map_config_state_input.item_name', 'source_schematics_map_config_state_input.liquid_name', 'source_schematics_map_config_state_result.config']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2658']['source_symbols'],
                )
        self.assertIn(
            'SourceSchematicState.source_schematics_map_config_state',
            ledger['N2658']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SchematicsMapConfigProof',
            ledger['N2658']['runtime_proof'],
        )
        for name in ['test_c08_schematics_map_config_registration', 'test_all_c08_schematics_map_config_input_evidence_is_exact', 'test_schematics_map_config_state', 'test_reference_graph_and_actual_c08_schematics_map_config']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2658']['tests'])
        for symbol_name in ['source_schematics_map_config_state_input.block_kind', 'source_schematics_map_config_state_input.value', 'source_schematics_map_config_state_input.position', 'source_schematics_map_config_state_input.item_name', 'source_schematics_map_config_state_input.liquid_name', 'source_schematics_map_config_state_result.config']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_map_config_state'))
        self.assertTrue(ledger['N2658']['deferred_exprs'])

    def test_all_c08_schematics_map_config_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_schematics_map_config_state_input.block_kind', 'source_schematics_map_config_state_input.value', 'source_schematics_map_config_state_input.position', 'source_schematics_map_config_state_input.item_name', 'source_schematics_map_config_state_input.liquid_name', 'source_schematics_map_config_state_result.config']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_map_config_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2658']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_map_config_state(self):
        schematic_state = SCHEMATIC_STATE.read_text(encoding='utf-8')
        # Schematics.mapConfig(Block, int, int)
        # (Schematics.java:672-679): Sorter/Unloader/
        # ItemSource return the item, LiquidSource
        # the liquid, MassDriver/ItemBridge the
        # unpacked point minus the position point,
        # LightBlock the raw value, anything else
        # null. After getMaxLaunchSize (Java 329) --
        # the last Schematics function in the file.
        for line in ['static func source_schematics_map_config_state(block_kind: String, value: int, position: int, item_name: Variant, liquid_name: Variant) -> Dictionary:', 'return {"config": item_name}', 'return {"config": liquid_name}', 'return {"config": Vector2i(px, py)}']:
            with self.subTest(line=line):
                self.assertIn(line, schematic_state)
        # Placement: mapConfig sits after
        # getMaxLaunchSize.
        self.assertLess(
            schematic_state.index('static func source_schematics_get_max_launch_size_state('),
            schematic_state.index('static func source_schematics_map_config_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_map_config(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsMapConfigProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_MAP_CONFIG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorDamageCostProof.gd'

PROOF_KEYS = ['cost_value', 'cost_is_float', 'cost_idempotent', 'cost_returns_float', 'cost_result_has_key', 'cost_result_size_one', 'cost_build', 'cost_liquid']

EXPECTED_EXPRS = ['    static float cost(Tile tile){', '        return 1f +', 'public class SectorDamage{']

INPUT_SYMBOLS = ['source_sector_damage_cost_input.static_and_solid', 'source_sector_damage_cost_input.build_present', 'source_sector_damage_cost_input.build_health', 'source_sector_damage_cost_input.build_block_size', 'source_sector_damage_cost_input.floor_is_liquid', 'source_sector_damage_cost_result.cost']


class C08SectorDamageCostTests(unittest.TestCase):
    def test_c08_sector_damage_cost_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SectorDamage.cost(Tile) (core/src/mindustry/maps/SectorDamage.java) is one of the six
        # bundled methods of N2645 (batch C8-33,
        # C8-29 SLOT-B12, Tier B,
        # the mixed singles x6 bundle
        # bundles into one slice number: same frame style,
        # MIRROR java_source; N2645 ports GenerateFilter.GenerateInput.tile(float, float), SectorDamage.cost(Tile), SerpuloPlanetGenerator.allowNumberedLaunch(Sector), Item.getAllOres(), ContentAsset.hashData(), Liquid.getAnimationFrame()):
        #     static float cost(Tile tile){
        #         return 1f +
        #             (tile.block().isStatic() && tile.solid() ? 200f : 0f) +
        #             (tile.build != null ? tile.build.health / (tile.build.block.size * tile.build.block.size) / 20f : 0f) +
        #             (tile.floor().isLiquid ? 10f : 0f);
        #     }
        # The N2645 ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644).
        self.assertIn(
            'SectorDamage.cost(Tile)',
            ledger['N2645']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2645']['source_symbols'])
        self.assertIn(
            'SourceMapsState.source_sector_damage_cost_state',
            ledger['N2645']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorDamageCostProof',
            ledger['N2645']['runtime_proof'],
        )
        for name in ['test_c08_sector_damage_cost_registration', 'test_all_c08_sector_damage_cost_input_evidence_is_exact', 'test_sector_damage_cost_state', 'test_reference_graph_and_actual_c08_sector_damage_cost']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2645']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_sector_damage_cost_state'))
        self.assertTrue(ledger['N2645']['deferred_exprs'])

    def test_all_c08_sector_damage_cost_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_sector_damage_cost_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/SectorDamage.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2645']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_damage_cost_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # SectorDamage.cost(Tile) (SectorDamage.java:160-164):
        #     static float cost(Tile tile){
        #         return 1f +
        #             (tile.block().isStatic() && tile.solid() ? 200f : 0f) +
        #             (tile.build != null ? tile.build.health / (tile.build.block.size * tile.build.block.size) / 20f : 0f) +
        #             (tile.floor().isLiquid ? 10f : 0f);
        #     }
        # Frame: every tile attribute arrives precomputed
        # (static-and-solid, build presence/health/block
        # size, floor-is-liquid); GD only evaluates the
        # one-line float sum. Package-private static in
        # Java -- the frame is the same pure function.
        for line in [
'static func source_sector_damage_cost_state(static_and_solid: bool, build_present: bool, build_health: float, build_block_size: int, floor_is_liquid: bool) -> Dictionary:',
'\treturn {"cost": 1.0 + (200.0 if static_and_solid else 0.0) + ((build_health / (build_block_size * build_block_size) / 20.0) if build_present else 0.0) + (10.0 if floor_is_liquid else 0.0)}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_map_preview_loader_get_dependencies_state("),
            state.index("static func source_sector_damage_cost_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_damage_cost(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorDamageCostProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_DAMAGE_COST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

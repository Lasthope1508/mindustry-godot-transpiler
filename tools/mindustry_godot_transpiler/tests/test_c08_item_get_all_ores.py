import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemGetAllOresProof.gd'

PROOF_KEYS = ['get_all_ores_value', 'get_all_ores_is_array', 'get_all_ores_idempotent', 'get_all_ores_returns_array', 'get_all_ores_result_has_key', 'get_all_ores_result_size_one', 'get_all_ores_empty', 'get_all_ores_preserves_order']

EXPECTED_EXPRS = ['    public static Seq<Item> getAllOres(){', '        return content.blocks().select(b -> b instanceof OreBlock).map(b -> b.itemDrop);', 'public class Item extends UnlockableContent implements Senseable{']

INPUT_SYMBOLS = ['source_item_get_all_ores_input.blocks', 'source_item_get_all_ores_result.ores']


class C08ItemGetAllOresTests(unittest.TestCase):
    def test_c08_item_get_all_ores_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Item.getAllOres() (core/src/mindustry/type/Item.java) is one of the six
        # bundled methods of N2645 (batch C8-33,
        # C8-29 SLOT-B12, Tier B,
        # the mixed singles x6 bundle
        # bundles into one slice number: same frame style,
        # MIRROR java_source; N2645 ports GenerateFilter.GenerateInput.tile(float, float), SectorDamage.cost(Tile), SerpuloPlanetGenerator.allowNumberedLaunch(Sector), Item.getAllOres(), ContentAsset.hashData(), Liquid.getAnimationFrame()):
        #     public static Seq<Item> getAllOres(){
        #         return content.blocks().select(b -> b instanceof OreBlock).map(b -> b.itemDrop);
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
            'Item.getAllOres()',
            ledger['N2645']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2645']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_item_get_all_ores_state',
            ledger['N2645']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ItemGetAllOresProof',
            ledger['N2645']['runtime_proof'],
        )
        for name in ['test_c08_item_get_all_ores_registration', 'test_all_c08_item_get_all_ores_input_evidence_is_exact', 'test_item_get_all_ores_state', 'test_reference_graph_and_actual_c08_item_get_all_ores']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2645']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_get_all_ores_state'))
        self.assertTrue(ledger['N2645']['deferred_exprs'])

    def test_all_c08_item_get_all_ores_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_get_all_ores_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Item.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2645']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_get_all_ores_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # Item.getAllOres() (Item.java:162-163):
        #     public static Seq<Item> getAllOres(){
        #         return content.blocks().select(b -> b instanceof OreBlock).map(b -> b.itemDrop);
        #     }
        # Frame: the block list arrives precomputed as
        # {is_ore: bool, item_drop: String} dicts; GD
        # does the select+map for real (Vars.content READ
        # is a lookup -- Tier B per C8-27 section 0.2).
        for line in [
'static func source_item_get_all_ores_state(blocks: Array) -> Dictionary:',
'\treturn {"ores": ores}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: getAllOres (Item.java:162) sits after
        # toString (Java 114) in the Item family, before
        # the Liquid toString that follows it.
        self.assertLess(
            state.index('static func source_item_to_string_state('),
            state.index('static func source_item_get_all_ores_state('),
        )
        self.assertLess(
            state.index('static func source_item_get_all_ores_state('),
            state.index('static func source_liquid_to_string_state('),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_get_all_ores(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemGetAllOresProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_GET_ALL_ORES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsResolveDependenciesProof.gd'

PROOF_KEYS = ['resolve_deps_linear_chain', 'resolve_deps_key_order', 'resolve_deps_missing_hard', 'resolve_deps_missing_soft', 'resolve_deps_circular', 'resolve_deps_disabled_hard', 'resolve_deps_disabled_soft', 'resolve_deps_invalid_after_ordered']

EXPECTED_EXPRS = ['    public OrderedMap<String, ModState> resolveDependencies(Seq<ModMeta> metas){', '        var context = new ModResolutionContext();', '            context.dependencies.put(meta.internalName, dependencies);', '            resolve(key, context);', '            context.visited.clear();', '        result.putAll(context.invalid);', '        return result;', 'public class Mods implements Loadable{']

INPUT_SYMBOLS = ['source_mods_resolve_dependencies_state_input.metas', 'source_mods_resolve_dependencies_state_input.keys', 'source_mods_resolve_dependencies_state_input.settings_enabled', 'source_mods_resolve_dependencies_state_result.result']


class C08ModsResolveDependenciesTests(unittest.TestCase):
    def test_c08_mods_resolve_dependencies_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mods.resolveDependencies(Seq) (mod/Mods.java) is one
        # of the two methods of N2665 (batch C8-37, C8-31 SLOT-C5, Tier C):
        #     public OrderedMap<String, ModState> resolveDependencies(Seq<ModMeta> metas){
        #         var context = new ModResolutionContext();
        #         ...
        #         for(var key : context.dependencies.keys()){
        #             if(context.ordered.contains(key)){
        #                 continue;
        #             }
        #             resolve(key, context);
        #             context.visited.clear();
        #         }
        #         ...
        #         result.putAll(context.invalid);
        #         return result;
        #     }
        # The N2665 ledger entry is shared by both bundled methods, so
        # this test asserts its own method/symbols/proof are present in
        # the combined entry (combined java_method, godot_owner and
        # runtime_proof use the "; " separator precedent of
        # N1800/N2585/N2603/N2604/N2605/N2608/N2623/N2624/N2625/N2626/
        # N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/
        # N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644/N2645/N2646/
        # N2647/N2648/N2649/N2650/N2651/N2652/N2653/N2654/N2655/N2656/
        # N2657/N2658/N2659/N2660/N2661/N2662/N2663/N2664).
        self.assertIn(
            'Mods.resolveDependencies(Seq)',
            ledger['N2665']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2665']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mods_resolve_dependencies_state',
            ledger['N2665']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModsResolveDependenciesProof',
            ledger['N2665']['runtime_proof'],
        )
        for name in ['test_c08_mods_resolve_dependencies_registration', 'test_all_c08_mods_resolve_dependencies_input_evidence_is_exact', 'test_mods_resolve_dependencies_state', 'test_reference_graph_and_actual_c08_mods_resolve_dependencies']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2665']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_resolve_dependencies_state'))
        self.assertTrue(ledger['N2665']['deferred_exprs'])

    def test_all_c08_mods_resolve_dependencies_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_resolve_dependencies_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2665']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_resolve_dependencies_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # Mods.resolveDependencies(Seq) (mod/Mods.java):
        # the GD function follows the frame of the
        # C8-31 SLOT-C5 draft: the metas arrive
        # precomputed as an Array of {internal_name,
        # dependencies, soft_dependencies} dicts, the
        # settings bools arrive precomputed, and the
        # top-level key order arrives precomputed as
        # `keys` (Java iterates context.dependencies.keys(),
        # arc ObjectMap hash order -- not insertion order,
        # so the caller supplies the order). GD builds
        # the ModResolutionContext itself and recurses
        # through source_mods_resolve_state.
        # Function order in the GD file follows the Java order:
        # list (1018) first, then resolveDependencies (1059),
        # then resolve (1089), all before Mod.getConfigFolder.
        self.assertIn('static func source_mods_resolve_dependencies_state(metas: Array, keys: Array, settings_enabled: Dictionary) -> Dictionary:', state_text)
        self.assertIn('return {"result": result}', state_text)
        self.assertLess(state_text.index('static func source_mods_list_state'), state_text.index('static func source_mods_resolve_dependencies_state'))
        self.assertLess(state_text.index('static func source_mods_resolve_dependencies_state'), state_text.index('static func source_mods_resolve_state'))
        self.assertLess(state_text.index('static func source_mods_resolve_state'), state_text.index('static func source_mod_get_config_folder_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_resolve_dependencies(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsResolveDependenciesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_RESOLVE_DEPENDENCIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

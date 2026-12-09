import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAPS_STATE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
MAP_PREVIEW_LOADER_GET_DEPENDENCIES_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapPreviewLoaderGetDependenciesProof.gd'

PROOF_KEYS = ['dependencies_has_one', 'dependencies_first_is_contentcreate', 'dependencies_exact_value', 'dependencies_is_array', 'dependencies_returns_array_not_string', 'dependencies_result_has_key', 'dependencies_result_single_key', 'dependencies_deterministic']

EXPECTED_EXPRS = [
    '    public Seq<AssetDescriptor> getDependencies(String fileName, Fi file, TextureParameter parameter){',
    '        return Seq.with(new AssetDescriptor<>("contentcreate", Content.class));',
    'public class MapPreviewLoader extends TextureLoader{',
]

INPUT_SYMBOLS = ['source_map_preview_loader_get_dependencies_state_result.dependencies']


class C08MapPreviewLoaderGetDependenciesTests(unittest.TestCase):
    def test_c08_map_preview_loader_get_dependencies_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapPreviewLoader.getDependencies(String, Fi, TextureParameter) (MapPreviewLoader.java:51-52) is the
        # seventh of the seven bundled methods of N2629 (C8-28 SLOT-A11, Tier A, draft section 4 --
        # the whole mixed-singles bundle bundles into
        # one slice number: same frame style, mirror
        # java_source; N2629 ports Liquid.willBoil() + MapLocales.containsProperty(String) + StatusEffect.reactsWith(StatusEffect) + PlanetGenerator.allowLanding(Sector) + SerpuloPlanetGenerator.allowLanding(Sector) + Maps.ShuffleMode.next(Gamemode, Map) + MapPreviewLoader.getDependencies(String, Fi, TextureParameter)):
        #     public Seq<AssetDescriptor> getDependencies(String fileName, Fi file, TextureParameter parameter){
        #         return Seq.with(new AssetDescriptor<>("contentcreate", Content.class));
        # on `public class MapPreviewLoader extends TextureLoader{` (MapPreviewLoader.java).
        # The N2629 ledger entry is shared by all seven bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628).
        self.assertIn(
            'MapPreviewLoader.getDependencies(String, Fi, TextureParameter)',
            ledger['N2629']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2629']['source_symbols'])
        self.assertIn(
            'SourceMapsState.source_map_preview_loader_get_dependencies_state',
            ledger['N2629']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapPreviewLoaderGetDependenciesProof',
            ledger['N2629']['runtime_proof'],
        )
        for name in [
            'test_c08_map_preview_loader_get_dependencies_registration',
            'test_all_c08_map_preview_loader_get_dependencies_input_evidence_is_exact',
            'test_map_preview_loader_get_dependencies_state',
            'test_reference_graph_and_actual_c08_map_preview_loader_get_dependencies',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2629']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_map_preview_loader_get_dependencies_state'))
        self.assertTrue(ledger['N2629']['deferred_exprs'])

    def test_all_c08_map_preview_loader_get_dependencies_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_map_preview_loader_get_dependencies_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/MapPreviewLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2629']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_preview_loader_get_dependencies_state(self):
        maps_state = MAPS_STATE.read_text(encoding='utf-8')
        # MapPreviewLoader.getDependencies(String, Fi, TextureParameter) (MapPreviewLoader.java:51-52)
        #         return Seq.with(new AssetDescriptor<>("contentcreate", Content.class));
        # A constant single descriptor: the map preview
        # always depends on the "contentcreate" Content asset.
        for line in ['static func source_map_preview_loader_get_dependencies_state() -> Dictionary:', 'return {"dependencies": ["contentcreate:Content"]}']:
            with self.subTest(line=line):
                self.assertIn(line, maps_state)
        # Placement: getDependencies sits after ShuffleMode.next
        # in the Maps state file (draft order).
        self.assertLess(
            maps_state.index('static func source_maps_shuffle_mode_next_state('),
            maps_state.index('static func source_map_preview_loader_get_dependencies_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = MAP_PREVIEW_LOADER_GET_DEPENDENCIES_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_preview_loader_get_dependencies(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapPreviewLoaderGetDependenciesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_PREVIEW_LOADER_GET_DEPENDENCIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

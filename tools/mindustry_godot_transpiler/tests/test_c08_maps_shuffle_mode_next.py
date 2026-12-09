import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAPS_STATE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
MAPS_SHUFFLE_MODE_NEXT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsShuffleModeNextProof.gd'

PROOF_KEYS = ['next_returns_chosen_name', 'next_returns_null_when_none', 'next_returns_int_id', 'next_returns_empty_name', 'next_deterministic', 'next_distinct_inputs', 'next_result_has_key', 'next_result_single_key']

EXPECTED_EXPRS = [
    '        public Map next(Gamemode mode, @Nullable Map previous){',
    '            return provider.next(mode, previous);',
    '    public enum ShuffleMode implements MapProvider{',
]

INPUT_SYMBOLS = ['source_maps_shuffle_mode_next_state_input.chosen_map', 'source_maps_shuffle_mode_next_state_result.next']


class C08MapsShuffleModeNextTests(unittest.TestCase):
    def test_c08_maps_shuffle_mode_next_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Maps.ShuffleMode.next(Gamemode, Map) (Maps.java:521-522) is the
        # sixth of the seven bundled methods of N2629 (C8-28 SLOT-A11, Tier A, draft section 4 --
        # the whole mixed-singles bundle bundles into
        # one slice number: same frame style, mirror
        # java_source; N2629 ports Liquid.willBoil() + MapLocales.containsProperty(String) + StatusEffect.reactsWith(StatusEffect) + PlanetGenerator.allowLanding(Sector) + SerpuloPlanetGenerator.allowLanding(Sector) + Maps.ShuffleMode.next(Gamemode, Map) + MapPreviewLoader.getDependencies(String, Fi, TextureParameter)):
        #     public Map next(Gamemode mode, @Nullable Map previous){
        #         return provider.next(mode, previous);
        # on `    public enum ShuffleMode implements MapProvider{` (Maps.java).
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
            'Maps.ShuffleMode.next(Gamemode, Map)',
            ledger['N2629']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2629']['source_symbols'])
        self.assertIn(
            'SourceMapsState.source_maps_shuffle_mode_next_state',
            ledger['N2629']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapsShuffleModeNextProof',
            ledger['N2629']['runtime_proof'],
        )
        for name in [
            'test_c08_maps_shuffle_mode_next_registration',
            'test_all_c08_maps_shuffle_mode_next_input_evidence_is_exact',
            'test_maps_shuffle_mode_next_state',
            'test_reference_graph_and_actual_c08_maps_shuffle_mode_next',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2629']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_shuffle_mode_next_state'))
        self.assertTrue(ledger['N2629']['deferred_exprs'])

    def test_all_c08_maps_shuffle_mode_next_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_shuffle_mode_next_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2629']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_shuffle_mode_next_state(self):
        maps_state = MAPS_STATE.read_text(encoding='utf-8')
        # Maps.ShuffleMode.next(Gamemode, Map) (Maps.java:521-522)
        #         return provider.next(mode, previous);
        # A delegate into the MapProvider carried by the
        # ShuffleMode enum value. The provider shuffle is
        # RANDOM and reads the live map list, so the frame
        # carries the already-chosen map precomputed.
        for line in ['static func source_maps_shuffle_mode_next_state(chosen_map: Variant) -> Dictionary:', 'return {"next": chosen_map}']:
            with self.subTest(line=line):
                self.assertIn(line, maps_state)
        # Placement: next (Maps.java:521) sits after getShuffleMode
        # (Maps.java:55) in the Maps family.
        self.assertLess(
            maps_state.index('static func source_maps_get_shuffle_mode_state('),
            maps_state.index('static func source_maps_shuffle_mode_next_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = MAPS_SHUFFLE_MODE_NEXT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_shuffle_mode_next(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsShuffleModeNextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_SHUFFLE_MODE_NEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

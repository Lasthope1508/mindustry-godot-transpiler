import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
LIQUID_WILL_BOIL_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidWillBoilProof.gd'

PROOF_KEYS = ['will_boil_below', 'will_boil_at_boil_point', 'will_boil_above', 'will_boil_zero_heat', 'will_boil_negative_boil_point', 'will_boil_high_boil_point', 'will_boil_returns_bool', 'will_boil_result_has_key']

EXPECTED_EXPRS = [
    '    public boolean willBoil(){',
    '        return Attribute.heat.env() >= boilPoint;',
    'public class Liquid extends UnlockableContent implements Senseable{',
]

INPUT_SYMBOLS = ['source_liquid_will_boil_state_input.heat_env', 'source_liquid_will_boil_state_input.boil_point', 'source_liquid_will_boil_state_result.will_boil']


class C08LiquidWillBoilTests(unittest.TestCase):
    def test_c08_liquid_will_boil_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Liquid.willBoil() (Liquid.java:111-112) is the
        # first of the seven bundled methods of N2629 (C8-28 SLOT-A11, Tier A, draft section 4 --
        # the whole mixed-singles bundle bundles into
        # one slice number: same frame style, mirror
        # java_source; N2629 ports Liquid.willBoil() + MapLocales.containsProperty(String) + StatusEffect.reactsWith(StatusEffect) + PlanetGenerator.allowLanding(Sector) + SerpuloPlanetGenerator.allowLanding(Sector) + Maps.ShuffleMode.next(Gamemode, Map) + MapPreviewLoader.getDependencies(String, Fi, TextureParameter)):
        #     public boolean willBoil(){
        #         return Attribute.heat.env() >= boilPoint;
        # on `public class Liquid extends UnlockableContent implements Senseable{` (Liquid.java).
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
            'Liquid.willBoil()',
            ledger['N2629']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2629']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_liquid_will_boil_state',
            ledger['N2629']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LiquidWillBoilProof',
            ledger['N2629']['runtime_proof'],
        )
        for name in [
            'test_c08_liquid_will_boil_registration',
            'test_all_c08_liquid_will_boil_input_evidence_is_exact',
            'test_liquid_will_boil_state',
            'test_reference_graph_and_actual_c08_liquid_will_boil',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2629']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_will_boil_state'))
        self.assertTrue(ledger['N2629']['deferred_exprs'])

    def test_all_c08_liquid_will_boil_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_will_boil_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2629']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_will_boil_state(self):
        content_registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Liquid.willBoil() (Liquid.java:111-112)
        #         return Attribute.heat.env() >= boilPoint;
        # A pure comparison on two precomputed floats: the
        # global heat attribute of the world-gen context
        # against the liquid's boil point (default 2f).
        # TRAP (>=, not >): at exactly the boil point the
        # result is true.
        for line in ['static func source_liquid_will_boil_state(heat_env: float, boil_point: float) -> Dictionary:', 'return {"will_boil": heat_env >= boil_point}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: willBoil (Java 111) sits after isHidden
        # (Java 102) and before canExtinguish (Java 115) in the Liquid family.
        self.assertLess(
            content_registry_state.index('static func source_liquid_is_hidden_state('),
            content_registry_state.index('static func source_liquid_will_boil_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_liquid_will_boil_state('),
            content_registry_state.index('static func source_liquid_can_extinguish_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = LIQUID_WILL_BOIL_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_will_boil(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidWillBoilProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_WILL_BOIL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
STATUS_EFFECT_REACTS_WITH_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectReactsWithProof.gd'

PROOF_KEYS = ['reacts_with_transition_present', 'reacts_with_transition_absent', 'reacts_with_returns_bool_not_int', 'reacts_with_returns_one_key_envelope', 'reacts_with_deterministic', 'reacts_with_stateless_across_calls', 'reacts_with_result_has_key', 'reacts_with_true_type_is_bool']

EXPECTED_EXPRS = [
    '    public boolean reactsWith(StatusEffect effect){',
    '        return transitions.containsKey(effect);',
    'public class StatusEffect extends UnlockableContent{',
]

INPUT_SYMBOLS = ['source_status_effect_reacts_with_state_input.has_transition', 'source_status_effect_reacts_with_state_result.reacts_with']


class C08StatusEffectReactsWithTests(unittest.TestCase):
    def test_c08_status_effect_reacts_with_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # StatusEffect.reactsWith(StatusEffect) (StatusEffect.java:211-212) is the
        # third of the seven bundled methods of N2629 (C8-28 SLOT-A11, Tier A, draft section 4 --
        # the whole mixed-singles bundle bundles into
        # one slice number: same frame style, mirror
        # java_source; N2629 ports Liquid.willBoil() + MapLocales.containsProperty(String) + StatusEffect.reactsWith(StatusEffect) + PlanetGenerator.allowLanding(Sector) + SerpuloPlanetGenerator.allowLanding(Sector) + Maps.ShuffleMode.next(Gamemode, Map) + MapPreviewLoader.getDependencies(String, Fi, TextureParameter)):
        #     public boolean reactsWith(StatusEffect effect){
        #         return transitions.containsKey(effect);
        # on `public class StatusEffect extends UnlockableContent{` (StatusEffect.java).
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
            'StatusEffect.reactsWith(StatusEffect)',
            ledger['N2629']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2629']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_status_effect_reacts_with_state',
            ledger['N2629']['godot_owner'],
        )
        self.assertIn(
            '/root/C08StatusEffectReactsWithProof',
            ledger['N2629']['runtime_proof'],
        )
        for name in [
            'test_c08_status_effect_reacts_with_registration',
            'test_all_c08_status_effect_reacts_with_input_evidence_is_exact',
            'test_status_effect_reacts_with_state',
            'test_reference_graph_and_actual_c08_status_effect_reacts_with',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2629']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_reacts_with_state'))
        self.assertTrue(ledger['N2629']['deferred_exprs'])

    def test_all_c08_status_effect_reacts_with_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_reacts_with_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2629']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_reacts_with_state(self):
        content_registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # StatusEffect.reactsWith(StatusEffect) (StatusEffect.java:211-212)
        #         return transitions.containsKey(effect);
        # A pure map-membership check: the effect reacts
        # with the given effect exactly when the
        # transitions map has an entry for it.
        for line in ['static func source_status_effect_reacts_with_state(has_transition: bool) -> Dictionary:', 'return {"reacts_with": has_transition}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: reactsWith (Java 211) sits after isHidden
        # (Java 93) and before toString (Java 244) in the StatusEffect family.
        self.assertLess(
            content_registry_state.index('static func source_status_effect_is_hidden_state('),
            content_registry_state.index('static func source_status_effect_reacts_with_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_status_effect_reacts_with_state('),
            content_registry_state.index('static func source_status_effect_to_string_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = STATUS_EFFECT_REACTS_WITH_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_reacts_with(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectReactsWithProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_REACTS_WITH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

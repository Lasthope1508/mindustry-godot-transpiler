import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR_STATE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorGetLockedTextProof.gd'

PROOF_KEYS = ['locked_text_shielded_branch', 'locked_text_foundation_branch', 'locked_text_super_fallback_preset_locked', 'locked_text_super_fallback_no_near_base', 'locked_text_shielded_needs_both_conditions', 'locked_text_returns_one_key_envelope', 'locked_text_deterministic', 'locked_text_stateless_across_calls']

EXPECTED_EXPRS = ['    public void getLockedText(Sector hovered, StringBuilder out){', '        if((hovered.preset == null || !hovered.preset.requireUnlock) && hovered.near().contains(Sector::hasBase)){', '            if(hovered.isShielded()){', '                out.append("[red]").append(Iconc.defense).append("[]").append(Core.bundle.get("sector.shielded"));', '                out.append("[red]").append(Iconc.cancel).append("[]").append(Blocks.coreFoundation.emoji()).append(Core.bundle.get("sector.foundationrequired"));', '        }else{', '            super.getLockedText(hovered, out);', 'public class SerpuloPlanetGenerator extends PlanetGenerator{']


class C08SerpuloPlanetGeneratorGetLockedTextTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_get_locked_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SerpuloPlanetGenerator.getLockedText(Sector,
        # StringBuilder)
        # (SerpuloPlanetGenerator.java:114-122) is
        # one of the six bundled planet/sector
        # compute methods of N2657 (batch C8-36
        # SLOT-B6, Tier B, MIRROR). VOID in Java --
        # GD returns the built string. Frame: the
        # preset gate (preset == null ||
        # !requireUnlock), the near-has-base check
        # and isShielded as precomputed bools; the
        # defense/cancel icons, the core-foundation
        # emoji and both bundle strings
        # precomputed; the super result (base
        # PlanetGenerator.getLockedText, same
        # slice) precomputed as base_locked_text
        # for the else branch. GD only picks the
        # branch and concatenates.
        self.assertIn(
            'SerpuloPlanetGenerator.getLockedText(Sector, StringBuilder)',
            ledger['N2657']['java_method'],
        )
        for symbol_name in ['source_serpulo_planet_generator_get_locked_text_state_input.preset_unlocked_or_null', 'source_serpulo_planet_generator_get_locked_text_state_input.near_has_base', 'source_serpulo_planet_generator_get_locked_text_state_input.is_shielded', 'source_serpulo_planet_generator_get_locked_text_state_input.defense_icon', 'source_serpulo_planet_generator_get_locked_text_state_input.cancel_icon', 'source_serpulo_planet_generator_get_locked_text_state_input.core_foundation_emoji', 'source_serpulo_planet_generator_get_locked_text_state_input.shielded_text', 'source_serpulo_planet_generator_get_locked_text_state_input.foundation_required_text', 'source_serpulo_planet_generator_get_locked_text_state_input.base_locked_text', 'source_serpulo_planet_generator_get_locked_text_state_result.locked_text']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2657']['source_symbols'],
                )
        self.assertIn(
            'SourcePlanetGeneratorState.source_serpulo_planet_generator_get_locked_text_state',
            ledger['N2657']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SerpuloPlanetGeneratorGetLockedTextProof',
            ledger['N2657']['runtime_proof'],
        )
        for name in ['test_c08_serpulo_planet_generator_get_locked_text_registration', 'test_all_c08_serpulo_planet_generator_get_locked_text_input_evidence_is_exact', 'test_serpulo_planet_generator_get_locked_text_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_get_locked_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2657']['tests'])
        for symbol_name in ['source_serpulo_planet_generator_get_locked_text_state_input.preset_unlocked_or_null', 'source_serpulo_planet_generator_get_locked_text_state_input.near_has_base', 'source_serpulo_planet_generator_get_locked_text_state_input.is_shielded', 'source_serpulo_planet_generator_get_locked_text_state_input.defense_icon', 'source_serpulo_planet_generator_get_locked_text_state_input.cancel_icon', 'source_serpulo_planet_generator_get_locked_text_state_input.core_foundation_emoji', 'source_serpulo_planet_generator_get_locked_text_state_input.shielded_text', 'source_serpulo_planet_generator_get_locked_text_state_input.foundation_required_text', 'source_serpulo_planet_generator_get_locked_text_state_input.base_locked_text', 'source_serpulo_planet_generator_get_locked_text_state_result.locked_text']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_get_locked_text_state'))
        self.assertTrue(ledger['N2657']['deferred_exprs'])

    def test_all_c08_serpulo_planet_generator_get_locked_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_serpulo_planet_generator_get_locked_text_state_input.preset_unlocked_or_null', 'source_serpulo_planet_generator_get_locked_text_state_input.near_has_base', 'source_serpulo_planet_generator_get_locked_text_state_input.is_shielded', 'source_serpulo_planet_generator_get_locked_text_state_input.defense_icon', 'source_serpulo_planet_generator_get_locked_text_state_input.cancel_icon', 'source_serpulo_planet_generator_get_locked_text_state_input.core_foundation_emoji', 'source_serpulo_planet_generator_get_locked_text_state_input.shielded_text', 'source_serpulo_planet_generator_get_locked_text_state_input.foundation_required_text', 'source_serpulo_planet_generator_get_locked_text_state_input.base_locked_text', 'source_serpulo_planet_generator_get_locked_text_state_result.locked_text']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_get_locked_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2657']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_get_locked_text_state(self):
        generator_state = GENERATOR_STATE.read_text(encoding='utf-8')
        # SerpuloPlanetGenerator.getLockedText(Sector,
        # StringBuilder)
        # (SerpuloPlanetGenerator.java:114-122):
        # shielded sectors get the red defense
        # line, unshielded ones the red cancel +
        # core-foundation line, otherwise the base
        # locked text. After allowLanding (Java
        # 96) and before Tantros getHeight in Java
        # order.
        for line in ['static func source_serpulo_planet_generator_get_locked_text_state(preset_unlocked_or_null: bool, near_has_base: bool, is_shielded: bool, defense_icon: String, cancel_icon: String, core_foundation_emoji: String, shielded_text: String, foundation_required_text: String, base_locked_text: String) -> Dictionary:', 'return {"locked_text": "[red]" + defense_icon + "[]" + shielded_text}', 'return {"locked_text": "[red]" + cancel_icon + "[]" + core_foundation_emoji + foundation_required_text}', 'return {"locked_text": base_locked_text}']:
            with self.subTest(line=line):
                self.assertIn(line, generator_state)
        # Placement: getLockedText sits after the
        # Serpulo allowLanding and before the
        # Tantros getHeight.
        self.assertLess(
            generator_state.index('static func source_serpulo_planet_generator_allow_landing_state('),
            generator_state.index('static func source_serpulo_planet_generator_get_locked_text_state('),
        )
        self.assertLess(
            generator_state.index('static func source_serpulo_planet_generator_get_locked_text_state('),
            generator_state.index('static func source_tantros_planet_generator_get_height_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_get_locked_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorGetLockedTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_GET_LOCKED_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

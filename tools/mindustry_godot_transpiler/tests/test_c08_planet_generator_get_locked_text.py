import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR_STATE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGeneratorGetLockedTextProof.gd'

PROOF_KEYS = ['locked_text_gray_prefix', 'locked_text_includes_icon', 'locked_text_includes_bundle', 'locked_text_exact_format', 'locked_text_is_string', 'locked_text_returns_one_key_envelope', 'locked_text_deterministic', 'locked_text_stateless_across_calls']

EXPECTED_EXPRS = ['    public void getLockedText(Sector hovered, StringBuilder out){', '        out.append("[gray]").append(Iconc.lock).append(" ").append(Core.bundle.get("locked"));', 'public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{']


class C08PlanetGeneratorGetLockedTextTests(unittest.TestCase):
    def test_c08_planet_generator_get_locked_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PlanetGenerator.getLockedText(Sector,
        # StringBuilder) (PlanetGenerator.java:46-47)
        # is one of the six bundled planet/sector
        # compute methods of N2657 (batch C8-36
        # SLOT-B6, Tier B, MIRROR). VOID in Java --
        # GD returns the built string. Frame: the
        # lock icon (Iconc.lock) and the bundle
        # "locked" string precomputed; GD only
        # concatenates "[gray]" + icon + " " + text.
        # rl=47 is the last statement line (no
        # return).
        self.assertIn(
            'PlanetGenerator.getLockedText(Sector, StringBuilder)',
            ledger['N2657']['java_method'],
        )
        for symbol_name in ['source_planet_generator_get_locked_text_state_input.lock_icon', 'source_planet_generator_get_locked_text_state_input.locked_text', 'source_planet_generator_get_locked_text_state_result.locked_text']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2657']['source_symbols'],
                )
        self.assertIn(
            'SourcePlanetGeneratorState.source_planet_generator_get_locked_text_state',
            ledger['N2657']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetGeneratorGetLockedTextProof',
            ledger['N2657']['runtime_proof'],
        )
        for name in ['test_c08_planet_generator_get_locked_text_registration', 'test_all_c08_planet_generator_get_locked_text_input_evidence_is_exact', 'test_planet_generator_get_locked_text_state', 'test_reference_graph_and_actual_c08_planet_generator_get_locked_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2657']['tests'])
        for symbol_name in ['source_planet_generator_get_locked_text_state_input.lock_icon', 'source_planet_generator_get_locked_text_state_input.locked_text', 'source_planet_generator_get_locked_text_state_result.locked_text']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_get_locked_text_state'))
        self.assertTrue(ledger['N2657']['deferred_exprs'])

    def test_all_c08_planet_generator_get_locked_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_planet_generator_get_locked_text_state_input.lock_icon', 'source_planet_generator_get_locked_text_state_input.locked_text', 'source_planet_generator_get_locked_text_state_result.locked_text']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_get_locked_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/PlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2657']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_generator_get_locked_text_state(self):
        generator_state = GENERATOR_STATE.read_text(encoding='utf-8')
        # PlanetGenerator.getLockedText(Sector,
        # StringBuilder) (PlanetGenerator.java:46-47):
        # "[gray]" + lock icon + " " + the bundle
        # "locked" string. Before allowLanding
        # (Java 55) in Java order -- the first
        # function in this file.
        for line in ['static func source_planet_generator_get_locked_text_state(lock_icon: String, locked_text: String) -> Dictionary:', 'return {"locked_text": "[gray]" + lock_icon + " " + locked_text}']:
            with self.subTest(line=line):
                self.assertIn(line, generator_state)
        # Placement: getLockedText sits before
        # allowLanding.
        self.assertLess(
            generator_state.index('static func source_planet_generator_get_locked_text_state('),
            generator_state.index('static func source_planet_generator_allow_landing_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_generator_get_locked_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGeneratorGetLockedTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GENERATOR_GET_LOCKED_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

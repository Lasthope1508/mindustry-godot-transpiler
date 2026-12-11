import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorFindLaunchCandidateProof.gd'

PROOF_KEYS = ['serpulo_planet_generator_find_launch_candidate_selected_near_numbered', 'serpulo_planet_generator_find_launch_candidate_selected_not_near_falls_to_near_find', 'serpulo_planet_generator_find_launch_candidate_near_find_first_numbered', 'serpulo_planet_generator_find_launch_candidate_numbered_via_being_played_core', 'serpulo_planet_generator_find_launch_candidate_attacked_baseless_not_numbered', 'serpulo_planet_generator_find_launch_candidate_require_unlock_delegates_super_loadout', 'serpulo_planet_generator_find_launch_candidate_require_unlock_delegates_super_near', 'serpulo_planet_generator_find_launch_candidate_no_candidate_null']

EXPECTED_EXPRS = ['    public @Nullable Sector findLaunchCandidate(Sector destination, @Nullable Sector selected){', '        if(destination.preset == null || !destination.preset.requireUnlock){', '            if(selected != null && selected.isNear(destination) && allowNumberedLaunch(selected)){', '                return destination.near().find(this::allowNumberedLaunch);', '            return super.findLaunchCandidate(destination, selected);']

INPUT_SYMBOLS = ['source_serpulo_planet_generator_find_launch_candidate_input.destination', 'source_serpulo_planet_generator_find_launch_candidate_input.selected', 'source_serpulo_planet_generator_find_launch_candidate_input.sectors', 'source_serpulo_planet_generator_find_launch_candidate_input.loadout', 'source_serpulo_planet_generator_find_launch_candidate_result.has_launch_sector', 'source_serpulo_planet_generator_find_launch_candidate_result.launch_sector_id']


class C08SerpuloPlanetGeneratorFindLaunchCandidateTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_find_launch_candidate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector)', ledger['N2710']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2710']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_planet_generator_find_launch_candidate_state', ledger['N2710']['godot_owner'])
        self.assertIn('/root/C08SerpuloPlanetGeneratorFindLaunchCandidateProof', ledger['N2710']['runtime_proof'])
        for name in ['test_c08_serpulo_planet_generator_find_launch_candidate_registration', 'test_all_c08_serpulo_planet_generator_find_launch_candidate_input_evidence_is_exact', 'test_serpulo_planet_generator_find_launch_candidate_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_find_launch_candidate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2710']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_find_launch_candidate_state'))
        self.assertTrue(ledger['N2710']['deferred_exprs'])

    def test_all_c08_serpulo_planet_generator_find_launch_candidate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_find_launch_candidate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2710']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_find_launch_candidate_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_serpulo_planet_generator_allow_landing_state('), state_text.index('static func source_serpulo_planet_generator_find_launch_candidate_state('))
        self.assertLess(state_text.index('static func source_serpulo_planet_generator_find_launch_candidate_state('), state_text.index('static func source_serpulo_planet_generator_get_locked_text_state('))
        self.assertIn('static func source_serpulo_planet_generator_find_launch_candidate_state(destination: Dictionary, selected: Dictionary, sectors: Array, loadout: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_find_launch_candidate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorFindLaunchCandidateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_FIND_LAUNCH_CANDIDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

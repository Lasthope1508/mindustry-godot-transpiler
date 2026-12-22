import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WavesGenerateFullProof.gd'

PROOF_KEYS = ['base_seed_exact', 'air_only_flare_species', 'naval_species_rows', 'attack_mega_groups', 'high_difficulty_boss_tier4_shift', 'low_difficulty_no_shift', 'air_and_naval_negative_seeds', 'determinism_and_state']

EXPECTED_EXPRS = ['    public static Seq<SpawnGroup> generate(float difficulty, Rand rand, boolean attack, boolean airOnly, boolean naval){', '        {flare, horizon, zenith, rand.chance(0.5) ? quad : antumbra, rand.chance(0.1) ? quad : eclipse}', '            species = Structs.filter(UnitType[].class, species, v -> v[0].flying);', '        int cap = 150;', '        float shieldStart = 30, shieldsPerWave = 20 + difficulty*30f;', '            UnitType[] curSpecies = Structs.random(rand, fspec);', '                int next = rand.random(8, 16) + (int)Mathf.lerp(5f, 0f, difficulty) + curTier * 4;', '                    unitAmount = f == start ? 1 : 6 / (int)scaling[ctier];', '                    end = f + next >= cap ? never : f + next;', '                    unitScaling = (difficulty < 0.4f ? rand.random(2.5f, 5f) : rand.random(1f, 4f)) * scaling[ctier];', '                    unitAmount = 3 / (int)scaling[ctier];', '                if(curTier < 3 || (rand.chance(0.05) && difficulty > 0.8)){', '        int bossTier = difficulty < 0.6 ? 3 : 4;', '            int amount = rand.random(1, 3 + (int)(difficulty*2));', '        int shift = Math.max((int)(difficulty * 14 - 5), 0);', '            group.begin -= shift;']

INPUT_SYMBOLS = ['source_waves_generate_full_state_input.difficulty', 'source_waves_generate_full_state_input.seed0', 'source_waves_generate_full_state_input.seed1', 'source_waves_generate_full_state_input.attack', 'source_waves_generate_full_state_input.air_only', 'source_waves_generate_full_state_input.naval', 'source_waves_generate_full_state_result.spawns', 'source_waves_generate_full_state_result.species', 'source_waves_generate_full_state_result.shift', 'source_waves_generate_full_state_result.boss_wave', 'source_waves_generate_full_state_result.boss_spacing', 'source_waves_generate_full_state_result.seed0', 'source_waves_generate_full_state_result.seed1', 'source_waves_generate_full_state_result.rand_calls']


class C08WavesGenerateFullTests(unittest.TestCase):
    def test_c08_waves_generate_full_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Waves.generate(float,Rand,boolean,boolean,boolean)', ledger['N2882']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2882']['source_symbols'])
        self.assertIn('SourceWavesState.source_waves_generate_full_state', ledger['N2882']['godot_owner'])
        self.assertIn('/root/C08WavesGenerateFullProof', ledger['N2882']['runtime_proof'])
        for name in ['test_c08_waves_generate_full_registration', 'test_all_c08_waves_generate_full_input_evidence_is_exact', 'test_waves_generate_full_state', 'test_reference_graph_and_actual_c08_waves_generate_full']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2882']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWavesState.source_waves_generate_full_state'))
        self.assertTrue(ledger['N2882']['deferred_exprs'])
        self.assertTrue(any('F5' in d and 'Rand' in d for d in ledger['N2882']['deferred_exprs']))

    def test_all_c08_waves_generate_full_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWavesState.source_waves_generate_full_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Waves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2882']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_waves_generate_full_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_waves_generate_full_state(', state)
        self.assertLess(state.index('static func source_waves_generate_rand_attack_air_state('), state.index('static func source_waves_generate_full_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_waves_generate_full(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WavesGenerateFullProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WAVES_GENERATE_FULL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DifficultyInfoProof.gd'

PROOF_KEYS = ['difficulty_info_value',
'difficulty_info_all_one',
'difficulty_info_trailing_newline',
'difficulty_info_partial',
'difficulty_info_returns_string',
'difficulty_info_result_has_key',
'difficulty_info_result_size_one',
'difficulty_info_idempotent']

EXPECTED_EXPRS = ['    public String info(){',
'        (enemyHealthMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemyHealthMultiplier", percentStat(enemyHealthMultiplier)) + "\\n") +',
'        return res.isEmpty() ? Core.bundle.get("difficulty.nomodifiers") : res;',
'public enum Difficulty{']

INPUT_SYMBOLS = ['source_difficulty_info_input.enemy_health_multiplier', 'source_difficulty_info_input.enemy_spawn_multiplier', 'source_difficulty_info_input.wave_time_multiplier', 'source_difficulty_info_input.health_line', 'source_difficulty_info_input.spawn_line', 'source_difficulty_info_input.wave_line', 'source_difficulty_info_input.nomodifiers_text', 'source_difficulty_info_result.info']


class C08DifficultyInfoTests(unittest.TestCase):
    def test_c08_difficulty_info_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Difficulty.info() (core/src/mindustry/game/Difficulty.java) is one of the three
        # bundled methods of N2646 (batch C8-34,
        # C8-29 SLOT-B13, Tier B,
        # the game compute singles x3 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2646 ports Schematic.powerConsumption(), Schematic.hasCore(), Difficulty.info()):
        #     public String info(){
        #         String res =
        #         (enemyHealthMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemyHealthMultiplier", percentStat(enemyHealthMultiplier)) + "\n") +
        #         (enemySpawnMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemySpawnMultiplier", percentStat(enemySpawnMultiplier)) + "\n") +
        #         (waveTimeMultiplier == 1f ? "" : Core.bundle.format("difficulty.waveTimeMultiplier", percentStatNeg(waveTimeMultiplier)) + "\n");
        #
        #         return res.isEmpty() ? Core.bundle.get("difficulty.nomodifiers") : res;
        # The N2646 ledger entry is shared by all three bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644/N2645).
        self.assertIn(
            'Difficulty.info()',
            ledger['N2646']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2646']['source_symbols'])
        self.assertIn(
            'SourceGameState.source_difficulty_info_state',
            ledger['N2646']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DifficultyInfoProof',
            ledger['N2646']['runtime_proof'],
        )
        for name in ['test_c08_difficulty_info_registration', 'test_all_c08_difficulty_info_input_evidence_is_exact', 'test_difficulty_info_state', 'test_reference_graph_and_actual_c08_difficulty_info']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2646']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_difficulty_info_state'))
        self.assertTrue(ledger['N2646']['deferred_exprs'])

    def test_all_c08_difficulty_info_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_difficulty_info_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Difficulty.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2646']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_difficulty_info_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # Difficulty.info() (core/src/mindustry/game/Difficulty.java)
        # Frame: The frame hands the three multipliers plus the precomputed bundle.format line texts (one per multiplier) and the precomputed "difficulty.nomodifiers" text; GD includes a line only when its multiplier differs from 1.0, appends a trailing newline per line, and falls back to the nomodifiers text when no line applies.
        for line in [
'static func source_difficulty_info_state(enemy_health_multiplier: float, enemy_spawn_multiplier: float, wave_time_multiplier: float, health_line: String, spawn_line: String, wave_line: String, nomodifiers_text: String) -> Dictionary:',
'\treturn {"info": res if not res.is_empty() else nomodifiers_text}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_difficulty_info_state("),
            state.index("static func source_difficulty_localized_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_difficulty_info(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DifficultyInfoProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DIFFICULTY_INFO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

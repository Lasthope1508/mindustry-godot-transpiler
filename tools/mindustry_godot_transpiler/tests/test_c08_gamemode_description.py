import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GamemodeDescriptionProof.gd'

PROOF_KEYS = ['gamemode_description_basic', 'gamemode_description_second', 'gamemode_description_is_string', 'gamemode_description_idempotent', 'gamemode_description_returns_string', 'gamemode_description_result_has_key', 'gamemode_description_result_size_one', 'gamemode_description_empty']

EXPECTED_EXPRS = ['    public String description(){', '        return Core.bundle.get("mode." + name() + ".description");', 'public enum Gamemode{']

INPUT_SYMBOLS = ['source_gamemode_description_input.mode_name', 'source_gamemode_description_input.description', 'source_gamemode_description_result.description']


class C08GamemodeDescriptionTests(unittest.TestCase):
    def test_c08_gamemode_description_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Gamemode.description() (core/src/mindustry/game/Gamemode.java) is one of the fourteen
        # bundled methods of N2634 (batch C8-31,
        # C8-29 SLOT-A16, Tier A,
        # draft section 1 -- the whole game enum/marker singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2634 ports Difficulty.localized(), Difficulty.percentStat(float), Difficulty.percentStatNeg(float), Gamemode.valid(Map), Gamemode.description(), Gamemode.toString(), MapMarkers.get(int), MapMarkers.has(int), MapMarkers.size(), MapObjectives.get(int), MapObjectives.any(), AttackIndicators.list(), SectorInfo.getExport(Item), SectorInfo.getImportRate(Planet, Item)):
        #         public String description(){
        #                 return Core.bundle.get("mode." + name() + ".description");
        # The N2634 ledger entry is shared by all fourteen bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633).
        self.assertIn(
            'Gamemode.description()',
            ledger['N2634']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2634']['source_symbols'])
        self.assertIn(
            'SourceGameState.source_gamemode_description_state',
            ledger['N2634']['godot_owner'],
        )
        self.assertIn(
            '/root/C08GamemodeDescriptionProof',
            ledger['N2634']['runtime_proof'],
        )
        for name in ['test_c08_gamemode_description_registration', 'test_all_c08_gamemode_description_input_evidence_is_exact', 'test_gamemode_description_state', 'test_reference_graph_and_actual_c08_gamemode_description']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2634']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_gamemode_description_state'))
        self.assertTrue(ledger['N2634']['deferred_exprs'])

    def test_all_c08_gamemode_description_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_gamemode_description_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Gamemode.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2634']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_gamemode_description_state(self):
        state = STATE_FILE.read_text(encoding='utf-8')
        # Gamemode.description() (core/src/mindustry/game/Gamemode.java)
        # Frame: Bundle lookup is precomputed; the frame hands the description string.
        for line in [
'static func source_gamemode_description_state(mode_name: String, description: String) -> Dictionary:',
'\treturn {"description": description}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_gamemode_description_state("),
            state.index("static func source_gamemode_to_string_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_gamemode_description(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GamemodeDescriptionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GAMEMODE_DESCRIPTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

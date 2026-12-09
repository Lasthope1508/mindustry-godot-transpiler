import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicHasCoreProof.gd'

PROOF_KEYS = ['schematic_has_core_value',
'schematic_has_core_absent',
'schematic_has_core_empty',
'schematic_has_core_single_true',
'schematic_has_core_returns_bool',
'schematic_has_core_result_has_key',
'schematic_has_core_result_size_one',
'schematic_has_core_idempotent']

EXPECTED_EXPRS = ['    public boolean hasCore(){',
'        return tiles.contains(s -> s.block instanceof CoreBlock);',
'public class Schematic implements Publishable, Comparable<Schematic>{']

INPUT_SYMBOLS = ['source_schematic_has_core_input.is_core', 'source_schematic_has_core_result.has_core']


class C08SchematicHasCoreTests(unittest.TestCase):
    def test_c08_schematic_has_core_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Schematic.hasCore() (core/src/mindustry/game/Schematic.java) is one of the three
        # bundled methods of N2646 (batch C8-34,
        # C8-29 SLOT-B13, Tier B,
        # the game compute singles x3 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2646 ports Schematic.powerConsumption(), Schematic.hasCore(), Difficulty.info()):
        #     public boolean hasCore(){
        #         return tiles.contains(s -> s.block instanceof CoreBlock);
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
            'Schematic.hasCore()',
            ledger['N2646']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2646']['source_symbols'])
        self.assertIn(
            'SourceSchematicState.source_schematic_has_core_state',
            ledger['N2646']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SchematicHasCoreProof',
            ledger['N2646']['runtime_proof'],
        )
        for name in ['test_c08_schematic_has_core_registration', 'test_all_c08_schematic_has_core_input_evidence_is_exact', 'test_schematic_has_core_state', 'test_reference_graph_and_actual_c08_schematic_has_core']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2646']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_has_core_state'))
        self.assertTrue(ledger['N2646']['deferred_exprs'])

    def test_all_c08_schematic_has_core_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_has_core_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2646']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematic_has_core_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # Schematic.hasCore() (core/src/mindustry/game/Schematic.java)
        # Frame: The frame hands the precomputed per-tile is-CoreBlock flags; GD checks whether any tile is a core.
        for line in [
'static func source_schematic_has_core_state(is_core: Array) -> Dictionary:',
'\treturn {"has_core": is_core.has(true)}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_schematic_has_core_state("),
            state.index("static func source_schematic_name_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematic_has_core(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicHasCoreProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATIC_HAS_CORE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

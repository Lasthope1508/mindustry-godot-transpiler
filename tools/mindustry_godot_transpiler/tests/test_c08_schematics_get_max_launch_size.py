import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsGetMaxLaunchSizeProof.gd'

PROOF_KEYS = ['schematics_get_max_launch_size_value',
'schematics_get_max_launch_size_is_int',
'schematics_get_max_launch_size_idempotent',
'schematics_get_max_launch_size_returns_int',
'schematics_get_max_launch_size_result_has_key',
'schematics_get_max_launch_size_result_size_one',
'schematics_get_max_launch_size_pad_zero',
'schematics_get_max_launch_size_formula']

EXPECTED_EXPRS = ['    public int getMaxLaunchSize(Block block){',
'        return block.size + maxLoadoutSchematicPad*2;',
'public class Schematics implements Loadable{']

INPUT_SYMBOLS = ['source_schematics_get_max_launch_size_input.block_size', 'source_schematics_get_max_launch_size_input.pad', 'source_schematics_get_max_launch_size_result.max_launch_size']


class C08SchematicsGetMaxLaunchSizeTests(unittest.TestCase):
    def test_c08_schematics_get_max_launch_size_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Schematics.getMaxLaunchSize(Block) (core/src/mindustry/game/Schematics.java) is one of the eleven
        # bundled methods of N2639 (batch C8-32,
        # C8-29 SLOT-A21, Tier A,
        # the Schematic/Schematics x11 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2639 ports Schematic.name(), Schematic.description(), Schematic.steamTag(), Schematic.compareTo(Schematic), Schematics.all(), Schematics.hasPreview(Schematic), Schematics.getLoadouts(CoreBlock), Schematics.getLoadouts(), Schematics.getDefaultLoadout(CoreBlock), Schematics.isDefaultLoadout(Schematic), Schematics.getMaxLaunchSize(Block)):
        #     public int getMaxLaunchSize(Block block){
        #         return block.size + maxLoadoutSchematicPad*2;
        # The N2639 ledger entry is shared by all eleven bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638).
        self.assertIn(
            'Schematics.getMaxLaunchSize(Block)',
            ledger['N2639']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2639']['source_symbols'])
        self.assertIn(
            'SourceSchematicState.source_schematics_get_max_launch_size_state',
            ledger['N2639']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SchematicsGetMaxLaunchSizeProof',
            ledger['N2639']['runtime_proof'],
        )
        for name in ['test_c08_schematics_get_max_launch_size_registration', 'test_all_c08_schematics_get_max_launch_size_input_evidence_is_exact', 'test_schematics_get_max_launch_size_state', 'test_reference_graph_and_actual_c08_schematics_get_max_launch_size']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2639']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_get_max_launch_size_state'))
        self.assertTrue(ledger['N2639']['deferred_exprs'])

    def test_all_c08_schematics_get_max_launch_size_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_get_max_launch_size_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2639']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_get_max_launch_size_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # Schematics.getMaxLaunchSize(Block) (core/src/mindustry/game/Schematics.java)
        # Frame: The frame hands the precomputed block size and pad; GD evaluates the one-line arithmetic verbatim.
        for line in [
'static func source_schematics_get_max_launch_size_state(block_size: int, pad: int) -> Dictionary:',
'\treturn {"max_launch_size": block_size + pad * 2}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_schematics_is_default_loadout_state("),
            state.index("static func source_schematics_get_max_launch_size_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_get_max_launch_size(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsGetMaxLaunchSizeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_GET_MAX_LAUNCH_SIZE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

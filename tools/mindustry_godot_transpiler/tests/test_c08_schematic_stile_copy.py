import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicStileCopyProof.gd'

PROOF_KEYS = ['stile_copy_value', 'stile_copy_is_dict', 'stile_copy_idempotent', 'stile_copy_returns_dict', 'stile_copy_result_has_key', 'stile_copy_result_size_one', 'stile_copy_block', 'stile_copy_rotation']

EXPECTED_EXPRS = ['        public Stile copy(){', '            return new Stile(block, x, y, config, rotation);', '    public static class Stile{']

INPUT_SYMBOLS = ['source_schematic_stile_copy_input.block', 'source_schematic_stile_copy_input.x', 'source_schematic_stile_copy_input.y', 'source_schematic_stile_copy_input.config', 'source_schematic_stile_copy_input.rotation', 'source_schematic_stile_copy_result.stile']


class C08SchematicStileCopyTests(unittest.TestCase):
    def test_c08_schematic_stile_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Schematic.Stile.copy() (core/src/mindustry/game/Schematic.java) is one of the seven
        # bundled methods of N2640 (batch C8-32,
        # C8-29 SLOT-A22, Tier A,
        # the mixed singles x7 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2640 ports SectorInfo.sectorDataMatches(Sector), SectorInfo.hasExport(Item), SectorInfo.getImportRates(Planet), ContentAsset.getFullPath(), Schematic.Stile.copy(), SectorInfo.ExportStat.toString(), PatchAsset.toString())):
        #         public Stile copy(){
        #             return new Stile(block, x, y, config, rotation);
        # The N2640 ledger entry is shared by all seven bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639).
        self.assertIn(
            'Schematic.Stile.copy()',
            ledger['N2640']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2640']['source_symbols'])
        self.assertIn(
            'SourceSchematicState.source_schematic_stile_copy_state',
            ledger['N2640']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SchematicStileCopyProof',
            ledger['N2640']['runtime_proof'],
        )
        for name in ['test_c08_schematic_stile_copy_registration', 'test_all_c08_schematic_stile_copy_input_evidence_is_exact', 'test_schematic_stile_copy_state', 'test_reference_graph_and_actual_c08_schematic_stile_copy']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2640']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_stile_copy_state'))
        self.assertTrue(ledger['N2640']['deferred_exprs'])

    def test_all_c08_schematic_stile_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_stile_copy_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2640']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematic_stile_copy_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # Schematic.Stile.copy() (core/src/mindustry/game/Schematic.java)
        #         public Stile copy(){
        #             return new Stile(block, x, y, config, rotation);
        # Frame: The copy constructor fields are precomputed; GD returns them as a
        # stile dictionary (the copy-constructor-to-dict frame).
        for line in [
'static func source_schematic_stile_copy_state(block: String, x: int, y: int, config: Variant, rotation: int) -> Dictionary:',
'	return {"stile": {"block": block, "x": x, "y": y, "config": config, "rotation": rotation}}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_schematic_compare_to_state("),
            state.index("static func source_schematic_stile_copy_state("),
        )
        self.assertLess(
            state.index("static func source_schematic_stile_copy_state("),
            state.index("static func source_schematics_all_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematic_stile_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicStileCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATIC_STILE_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

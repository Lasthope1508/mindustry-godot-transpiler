import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoAnyExportsProof.gd'

PROOF_KEYS = ['any_true', 'any_is_bool', 'any_idempotent', 'any_returns_bool', 'any_result_has_key', 'any_result_size_one', 'any_empty', 'any_below']

EXPECTED_EXPRS = ['    public boolean anyExports(){', '        return returnf >= 0.01f;', 'public class SectorInfo{']

INPUT_SYMBOLS = ['source_sector_info_any_exports_input.means', 'source_sector_info_any_exports_result.any_exports']


class C08SectorInfoAnyExportsTests(unittest.TestCase):
    def test_c08_sector_info_any_exports_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SectorInfo.anyExports() (core/src/mindustry/game/SectorInfo.java) is one of the five
        # bundled methods of N2647 (batch C8-34,
        # C8-29 SLOT-B14, Tier B,
        # the SectorInfo + objectives x5 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2647 ports SectorInfo.exportRates(), SectorInfo.anyExports(), SectorInfo.importStats(Planet), MapObjectives.DestroyBlocksObjective.progress(), MapObjectives.TimerObjective.text()):
        #     public boolean anyExports(){
        #         if(export.size == 0) return false;
        #         returnf = 0f;
        #         export.each((i, e) -> returnf += e.mean);
        #         return returnf >= 0.01f;
        #     }
        # The N2647 ledger entry is shared by all five bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644/N2645/N2646).
        self.assertIn(
            'SectorInfo.anyExports()',
            ledger['N2647']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2647']['source_symbols'])
        self.assertIn(
            'SourceSectorInfoState.source_sector_info_any_exports_state',
            ledger['N2647']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorInfoAnyExportsProof',
            ledger['N2647']['runtime_proof'],
        )
        for name in ['test_c08_sector_info_any_exports_registration', 'test_all_c08_sector_info_any_exports_input_evidence_is_exact', 'test_sector_info_any_exports_state', 'test_reference_graph_and_actual_c08_sector_info_any_exports']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2647']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_any_exports_state'))
        self.assertTrue(ledger['N2647']['deferred_exprs'])

    def test_all_c08_sector_info_any_exports_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_any_exports_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2647']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_any_exports_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # SectorInfo.anyExports() (SectorInfo.java:329-334):
        #     public boolean anyExports(){
        #         if(export.size == 0) return false;
        #         returnf = 0f;
        #         export.each((i, e) -> returnf += e.mean);
        #         return returnf >= 0.01f;
        #     }
        # Frame: the export means arrive precomputed as a
        # float array; the scratch field `returnf` must NOT
        # become a GD field -- GD sums into a local. The
        # empty-export early return is the empty array.
        for line in [
'static func source_sector_info_any_exports_state(means: Array) -> Dictionary:',
'\tif means.is_empty():',
'\t\treturn {"any_exports": false}',
'\tvar total := 0.0',
'\tfor mean in means:',
'\t\ttotal += mean',
'\treturn {"any_exports": total >= 0.01}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_sector_info_any_exports_state("),
            state.index("static func source_sector_info_import_stats_state("),
        )
        self.assertLess(
            state.index("static func source_sector_info_any_exports_state("),
            state.index("static func source_sector_info_export_stat_to_string_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_any_exports(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoAnyExportsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_ANY_EXPORTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

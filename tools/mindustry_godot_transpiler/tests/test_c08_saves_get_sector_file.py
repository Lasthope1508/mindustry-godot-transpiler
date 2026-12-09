import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesGetSectorFileProof.gd'

PROOF_KEYS = ['saves_get_sector_file_basic', 'saves_get_sector_file_id_zero', 'saves_get_sector_file_idempotent', 'saves_get_sector_file_result_has_key', 'saves_get_sector_file_result_size_one', 'saves_get_sector_file_is_string', 'saves_get_sector_file_extension_other', 'saves_get_sector_file_planet_other']

EXPECTED_EXPRS = [
    '    public Fi getSectorFile(Sector sector){',
    '        return saveDirectory.child("sector-" + sector.planet.name + "-" + sector.id + "." + saveExtension);',
    'public class Saves{',
]

INPUT_SYMBOLS = ['source_saves_get_sector_file_input.save_dir', 'source_saves_get_sector_file_input.planet_name', 'source_saves_get_sector_file_input.sector_id', 'source_saves_get_sector_file_input.extension', 'source_saves_get_sector_file_result.sector_file']


class C08SavesGetSectorFileTests(unittest.TestCase):
    def test_c08_saves_get_sector_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Saves.getSectorFile(Sector) (core/src/mindustry/game/Saves.java) is one of the twelve
        # bundled methods of N2633 (batch C8-31,
        # C8-29 SLOT-A15, Tier A,
        # draft section 1 -- the whole Saves/Universe singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2633 ports Saves.getLastSector(), Saves.getCurrent(), Saves.getTotalPlaytime(), Saves.isSaving(), Saves.getSectorFile(Sector), Saves.getSaveSlots(), Saves.SaveSlot.isAutosave(), Saves.SaveSlot.isBeingPlayed(), Saves.SaveSlot.hasExternalAssets(), Universe.turn(), Universe.secondsMod(float, float), Universe.secondsf()):
        #         public Fi getSectorFile(Sector sector){
        #                 return saveDirectory.child("sector-" + sector.planet.name + "-" + sector.id + "." + saveExtension);
        # The N2633 ledger entry is shared by all twelve bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632).
        self.assertIn(
            'Saves.getSectorFile(Sector)',
            ledger['N2633']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2633']['source_symbols'])
        self.assertIn(
            'SourceSavesState.source_saves_get_sector_file_state',
            ledger['N2633']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SavesGetSectorFileProof',
            ledger['N2633']['runtime_proof'],
        )
        for name in ['test_c08_saves_get_sector_file_registration', 'test_all_c08_saves_get_sector_file_input_evidence_is_exact', 'test_saves_get_sector_file_state', 'test_reference_graph_and_actual_c08_saves_get_sector_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2633']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_get_sector_file_state'))
        self.assertTrue(ledger['N2633']['deferred_exprs'])

    def test_all_c08_saves_get_sector_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_get_sector_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2633']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_get_sector_file_state(self):
        state = STATE_FILE.read_text(encoding='utf-8')
        # Saves.getSectorFile(Sector) (core/src/mindustry/game/Saves.java)
        # Frame: Fi.child() is modeled by plain path concatenation; saveDirectory and saveExtension arrive precomputed.
        for line in [
        'static func source_saves_get_sector_file_state(save_dir: String, planet_name: String, sector_id: int, extension: String) -> Dictionary:',
'\treturn {"sector_file": save_dir + "/sector-" + planet_name + "-" + str(sector_id) + "." + extension}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_saves_get_sector_file_state("),
            state.index("static func source_saves_get_save_slots_state("),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_get_sector_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesGetSectorFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_GET_SECTOR_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

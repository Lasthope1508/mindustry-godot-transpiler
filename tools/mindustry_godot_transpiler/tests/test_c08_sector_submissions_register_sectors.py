import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorSubmissionsRegisterSectorsProof.gd'

PROOF_KEYS = ['register_sectors_count', 'register_sectors_first', 'register_sectors_last_show_hidden', 'register_sectors_shield_sectors', 'register_sectors_presets', 'register_sectors_capture_wave', 'register_sectors_default_wave_difficulty', 'register_sectors_keys']

EXPECTED_EXPRS = ['    public static void registerSectors(){', '        registerSerpuloSector(76, "Tyrant-classZzz", "https://discord.com/channels/391020510269669376/1379926833411391580/1479890094486716499", -1, 8f);', '        .showHidden = true;', '        Planets.serpulo.sectors.get(27).preset.shieldSectors.addAll(Planets.serpulo.sectors.get(246), Planets.serpulo.sectors.get(244), Planets.serpulo.sectors.get(242));', '        new SectorPreset("fallenVessel", serpulo, -1){{', '        new SectorPreset("geothermalStronghold", serpulo, 264){{', '        new SectorPreset("cruxscape", serpulo, 54){{']

INPUT_SYMBOLS = ['source_sector_submissions_register_sectors_state_result.registrations', 'source_sector_submissions_register_sectors_state_result.count', 'source_sector_submissions_register_sectors_state_result.ops', 'source_sector_submissions_register_sectors_state_result.presets']


class C08SectorSubmissionsRegisterSectorsTests(unittest.TestCase):
    def test_c08_sector_submissions_register_sectors_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorSubmissions.registerSectors()', ledger['N2831']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2831']['source_symbols'])
        self.assertIn('SourceMapsState.source_sector_submissions_register_sectors_state', ledger['N2831']['godot_owner'])
        self.assertIn('/root/C08SectorSubmissionsRegisterSectorsProof', ledger['N2831']['runtime_proof'])
        for name in ['test_c08_sector_submissions_register_sectors_registration', 'test_all_c08_sector_submissions_register_sectors_input_evidence_is_exact', 'test_sector_submissions_register_sectors_state', 'test_reference_graph_and_actual_c08_sector_submissions_register_sectors']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2831']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_sector_submissions_register_sectors_state'))
        self.assertTrue(ledger['N2831']['deferred_exprs'])

    def test_all_c08_sector_submissions_register_sectors_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_sector_submissions_register_sectors_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/SectorSubmissions.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2831']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_submissions_register_sectors_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_sector_submissions_register_sectors_state() -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_sector_submissions_get_sector_thread_state('),
            state.index('static func source_sector_submissions_register_sectors_state('),
        )
        self.assertLess(
            state.index('static func source_sector_submissions_register_sectors_state('),
            state.index('static func source_sector_submissions_register_serpulo_sector_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_submissions_register_sectors(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorSubmissionsRegisterSectorsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_SUBMISSIONS_REGISTER_SECTORS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

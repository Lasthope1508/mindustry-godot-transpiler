import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameLoopRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LogicSectorCaptureProof.gd'

PROOF_KEYS = ['sc_null_sector_early_return', 'sc_waves_off_always', 'sc_initial_first_capture', 'sc_initial_recapture', 'sc_event_before_attack_off', 'sc_processors_disabled', 'sc_save_headless_skip', 'sc_save_client_skip']

EXPECTED_EXPRS = ['    public static void sectorCapture(){', '        state.rules.waves = false;', '        if(state.rules.sector == null){', '            state.rules.attackMode = false;', '        boolean initial = !state.rules.sector.info.wasCaptured;', '        state.rules.sector.info.wasCaptured = true;', '        Events.fire(new SectorCaptureEvent(state.rules.sector, initial));', '        state.rules.disableWorldProcessors = true;', '        Call.clearObjectives();', '        if(!headless && !net.client()){', '            control.saves.saveSector(state.rules.sector);']

INPUT_SYMBOLS = ['source_logic_sector_capture_state_input.sector', 'source_logic_sector_capture_state_input.headless', 'source_logic_sector_capture_state_input.net_client', 'source_logic_sector_capture_state_result.ops', 'source_logic_sector_capture_state_result.waves', 'source_logic_sector_capture_state_result.attack_mode', 'source_logic_sector_capture_state_result.disable_world_processors', 'source_logic_sector_capture_state_result.initial', 'source_logic_sector_capture_state_result.was_captured', 'source_logic_sector_capture_state_result.net_client_checked', 'source_logic_sector_capture_state_result.saved']


class LogicSectorCaptureTests(unittest.TestCase):
    def test_c08_logic_sector_capture_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Logic.sectorCapture()', ledger['N2813']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2813']['source_symbols'])
        self.assertIn('SourceGameLoopRuntimeState.source_logic_sector_capture_state', ledger['N2813']['godot_owner'])
        self.assertIn('/root/C08LogicSectorCaptureProof', ledger['N2813']['runtime_proof'])
        for name in ['test_c08_logic_sector_capture_registration', 'test_all_c08_logic_sector_capture_input_evidence_is_exact', 'test_logic_sector_capture_state', 'test_reference_graph_and_actual_c08_logic_sector_capture']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2813']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_sector_capture_state'))
        self.assertTrue(ledger['N2813']['deferred_exprs'])

    def test_all_c08_logic_sector_capture_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_sector_capture_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Logic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2813']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_logic_sector_capture_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_logic_update_weather_state('), state_text.index('static func source_logic_sector_capture_state('))
        self.assertLess(state_text.index('static func source_logic_sector_capture_state('), state_text.index('static func source_logic_researched_state('))
        self.assertIn('static func source_logic_sector_capture_state(sector: Variant, headless: bool, net_client: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_logic_sector_capture(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LogicSectorCaptureProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOGIC_SECTOR_CAPTURE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

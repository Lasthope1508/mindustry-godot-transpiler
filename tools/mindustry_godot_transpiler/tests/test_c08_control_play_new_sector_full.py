import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlPlayNewSectorFullProof.gd'

PROOF_KEYS = ['full_ops_java_order', 'full_attempts_incremented', 'full_sector_identity', 'full_origin_destination_same', 'full_params_identity', 'full_null_before_play_skipped', 'full_null_origin_passthrough', 'full_reloader_identity']

EXPECTED_EXPRS = ['public class Control implements ApplicationListener, Loadable{', '    public void playNewSector(@Nullable Sector origin, Sector sector, WorldReloader reloader, WorldParams params, @Nullable Runnable beforePlay){', '        reloader.begin();', '        world.loadSector(sector, params);', '        state.rules.sector = sector;', '        sector.info.origin = origin;', '        sector.info.destination = origin;', '        sector.info.attempts ++;', '        if(beforePlay != null){', '            beforePlay.run();', '        logic.play();', '        control.saves.saveSector(sector);', '        Events.fire(new SectorLaunchEvent(sector));', '        Events.fire(Trigger.newGame);', '        reloader.end();', '        state.set(State.playing);']

INPUT_SYMBOLS = ['source_control_play_new_sector_full_state_input.origin', 'source_control_play_new_sector_full_state_input.sector', 'source_control_play_new_sector_full_state_input.reloader', 'source_control_play_new_sector_full_state_input.params', 'source_control_play_new_sector_full_state_input.before_play', 'source_control_play_new_sector_full_state_input.attempts', 'source_control_play_new_sector_full_state_result.ops', 'source_control_play_new_sector_full_state_result.attempts', 'source_control_play_new_sector_full_state_result.origin', 'source_control_play_new_sector_full_state_result.sector', 'source_control_play_new_sector_full_state_result.reloader']


class C08ControlPlayNewSectorFullTests(unittest.TestCase):
    def test_c08_control_play_new_sector_full_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable)', ledger['N2752']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2752']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_play_new_sector_full_state', ledger['N2752']['godot_owner'])
        self.assertIn('/root/C08ControlPlayNewSectorFullProof', ledger['N2752']['runtime_proof'])
        for name in ['test_c08_control_play_new_sector_full_registration', 'test_all_c08_control_play_new_sector_full_input_evidence_is_exact', 'test_control_play_new_sector_full_state', 'test_reference_graph_and_actual_c08_control_play_new_sector_full']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2752']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_new_sector_full_state'))
        self.assertTrue(ledger['N2752']['deferred_exprs'])

    def test_all_c08_control_play_new_sector_full_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_new_sector_full_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2752']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_play_new_sector_full_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_control_play_new_sector_state('), state_text.index('static func source_control_play_new_sector_full_state('))
        self.assertLess(state_text.index('static func source_control_play_new_sector_full_state('), state_text.index('static func source_control_is_high_score_state('))
        self.assertIn('static func source_control_play_new_sector_full_state(origin: Variant, sector: Variant, reloader: Variant, params: Variant, before_play: Variant, attempts: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_play_new_sector_full(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlPlayNewSectorFullProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_PLAY_NEW_SECTOR_FULL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

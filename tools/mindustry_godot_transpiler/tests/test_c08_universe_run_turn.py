import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseRunTurnProof.gd'

PROOF_KEYS = ['turn_and_seconds', 'planet_skip_groups', 'legacy_clear_export', 'production_cap_negative', 'export_cap_import', 'attacked_frozen', 'invasion_played_sector', 'invasion_unplayed_and_event_save']

EXPECTED_EXPRS = ['    public void runTurn(){', '        turn++;', '        int newSecondsPassed = (int)(turnDuration / 60);', '        Planet current = state.getPlanet();', '            if(current != null && current != planet && !current.updateGroup.contains(planet) && !planet.updateGroup.contains(current)){', '            if(planet.campaignRules.legacyLaunchPads){', '                    if(sector.hasBase() && !sector.isBeingPlayed()){', '                        sector.info.lastImported.clear();', '                    if(sector.hasBase() && !sector.isBeingPlayed() && !sector.isAttacked()){', '                        if(sector.info.destination != null){', '                            Sector to = sector.info.destination;', '                            if(to.hasBase() && to.planet == planet){', '                                ItemSeq items = new ItemSeq();', '                                sector.info.export.each((item, stat) -> items.add(item, (int)(stat.mean * newSecondsPassed)));', '                                to.addItems(items);', '                                to.info.lastImported.add(items);', '                if(sector.hasBase()){', '                    if(sector.info.importRateCache != null){', '                        sector.info.refreshImportRates(planet);', '                    if(sector.isAttacked()){', '                        sector.info.minutesCaptured = 0;', '                        sector.info.minutesCaptured += turnDuration / 60 / 60;', '                    if(!sector.isAttacked()){', '                        if(!sector.isBeingPlayed()){', '                            sector.info.production.each((item, stat) -> sector.info.items.add(item, Math.min((int)(stat.mean * newSecondsPassed), sector.info.storageCapacity - sector.info.items.get(item))));', '                            if(planet.campaignRules.legacyLaunchPads){', '                                    if(sector.info.items.get(item) <= 0 && sector.info.production.get(item, ExportStat::new).mean < 0 && stat.mean > 0){', '                                        stat.mean = Math.min(sector.info.lastImported.get(item) / (float)newSecondsPassed, stat.mean);', '                            sector.info.items.checkNegative();', '                            sector.saveInfo();', '                        if(sector.planet.campaignRules.sectorInvasion && sector.info.minutesCaptured > invasionGracePeriod && sector.info.hasSpawns){', '                            int count = sector.near().count(s -> s.hasEnemyBase() && !s.hasBase() && (s.preset == null || !s.preset.requireUnlock));', '                            if(count > 0 && Mathf.chance(baseInvasionChance * (0.8f + (count - 1) * 0.3f))){', '                                int waveMax = Math.max(sector.info.winWave, sector.isBeingPlayed() ? state.wave : sector.info.wave) + Mathf.random(2, 4) * 5;', '                                if(sector.isBeingPlayed()){', '                                    state.rules.winWave = waveMax;', '                                    state.rules.waves = true;', '                                    state.rules.attackMode = false;', '                                    planet.campaignRules.apply(planet, state.rules); //enabling waves may force changes in campaign rules', '                                    if(net.server()){', '                                        Call.setRules(state.rules);', '                                    sector.info.winWave = waveMax;', '                                    sector.info.waves = true;', '                                    sector.info.attack = false;', '                                    sector.saveInfo();', '                                Events.fire(new SectorInvasionEvent(sector));', '        Events.fire(new TurnEvent());']

INPUT_SYMBOLS = ['source_universe_run_turn_state_input.context', 'source_universe_run_turn_state_result.turn', 'source_universe_run_turn_state_result.new_seconds_passed', 'source_universe_run_turn_state_result.planets', 'source_universe_run_turn_state_result.ops', 'source_universe_run_turn_state_result.events', 'source_universe_run_turn_state_result.save_called', 'source_universe_run_turn_state_result.transfers']


class C08UniverseRunTurnTests(unittest.TestCase):
    def test_c08_universe_run_turn_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.runTurn()', ledger['N2839']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2839']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_run_turn_state', ledger['N2839']['godot_owner'])
        self.assertIn('/root/C08UniverseRunTurnProof', ledger['N2839']['runtime_proof'])
        for name in ['test_c08_universe_run_turn_registration', 'test_all_c08_universe_run_turn_input_evidence_is_exact', 'test_universe_run_turn_state', 'test_reference_graph_and_actual_c08_universe_run_turn']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2839']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUniverseState.source_universe_run_turn_state'))
        self.assertTrue(ledger['N2839']['deferred_exprs'])

    def test_all_c08_universe_run_turn_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_run_turn_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Universe.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2839']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_universe_run_turn_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_universe_run_turn_state(context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('static func source_universe_get_loadout_state('), state.index('static func source_universe_run_turn_state('))
        self.assertLess(state.index('static func source_universe_run_turn_state('), state.index('static func source_universe_update_net_seconds_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_run_turn(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseRunTurnProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_RUN_TURN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

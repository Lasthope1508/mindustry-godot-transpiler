import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlPlaySectorReloaderProof.gd'

PROOF_KEYS = ['current_save_guard', 'preset_unlock_and_hide', 'clear_save_short_circuit', 'slot_load_playing', 'new_sector_fallbacks', 'spawn_null_early_return', 'damage_repopulate', 'plan_carry_condition', 'save_exception_recovery', 'clear_sectors_bypass']

EXPECTED_EXPRS = ['    void playSector(@Nullable Sector origin, Sector sector, WorldReloader reloader){', '            if(saves.getCurrent() != null && state.isGame()){', '                control.saves.getCurrent().save();', '                control.saves.resetSave();', '                sector.preset.quietUnlock();', '            ui.planet.hide();', '            SaveSlot slot = sector.save;', '            sector.planet.setLastSector(sector);', '            boolean clearSave = sector.planet.clearSectorOnLose || sector.planet.campaignRules.clearSectorOnLose;', '            if(slot != null && !clearSectors && (!clearSave || sector.info.hasCore)){', '                    boolean hadNoCore = !sector.info.hasCore;', '                    reloader.begin();', '                    slot.load(world.makeSectorContext(sector));', '                    slot.setAutosave(true);', '                    state.rules.sector = sector;', '                    state.rules.cloudColor = sector.planet.landCloudColor;', '                    if(state.rules.defaultTeam.cores().isEmpty() || hadNoCore){', '                        if(clearSave || sector.info.spawnPosition == 0 || !sector.info.sectorDataMatches(sector)){', '                            playNewSector(origin, sector, reloader);', '                            int spawnPos = sector.info.spawnPosition;', '                            Tile spawn = world.tile(spawnPos);', '                            if(spawn == null){', '                            spawn.setBlock(sector.planet.defaultCore, state.rules.defaultTeam);', '                            SectorDamage.apply(1f);', '                            var previousPlans = state.rules.defaultTeam.data().plans.toArray(BlockPlan.class);', '                            var previousBuildings = state.rules.defaultTeam.data().buildings.<Building>toArray(Building.class);', '                            var previousDerelicts = Team.derelict.data().buildings.<Building>toArray(Building.class);', '                            logic.reset();', '                                corePositionOverride = spawnPos;', '                                for(var generatedDerelict : Team.derelict.data().buildings.<Building>toArray(Building.class)){', '                                    generatedDerelict.tile.remove();', '                                for(var build : previousDerelicts){', '                                    if(tile != null && tile.build == null && Build.validPlace(build.block, Team.derelict, build.tileX(), build.tileY(), build.rotation, false, false)){', '                                        tile.setBlock(build.block, Team.derelict, build.rotation, () -> build);', '                                    if(build.power != null){', '                                        build.power.graph = new PowerGraph();', '                                        build.power.links.clear();', '                                    if(tile != null && tile.build == null && Build.validPlace(build.block, state.rules.defaultTeam, build.tileX(), build.tileY(), build.rotation, false, false)){', '                                        build.addPlan(false, true);', '                                        tile.setBlock(build.block, state.rules.defaultTeam, build.rotation, () -> build);', '                                        build.changeTeam(Team.derelict);', '                                        build.dropped(); //TODO: call pickedUp too? this may screw up power networks in a major way as they refer to potentially deleted entities', '                                    if(build.isValid()){', '                                        build.updateProximity();', '                                for(var plan : previousPlans){', '                                    var build = world.build(plan.x, plan.y);', '                                    if(!(build != null && build.block == plan.block && build.tileX() == plan.x && build.tileY() == plan.y && build.team != state.rules.waveTeam)){', '                                        teamData.plans.add(plan);', '                                renderer.minimap.updateAll();', '                        state.set(State.playing);', '                        reloader.end();', '                }catch(SaveException e){', '                    sector.save = null;', '                    Time.runTask(10f, () -> ui.showErrorMessage("@save.corrupted"));', '                    slot.delete();', '                    playSector(origin, sector);', '                playNewSector(origin, sector, reloader);']

INPUT_SYMBOLS = ['source_control_play_sector_reloader_state_input.origin', 'source_control_play_sector_reloader_state_input.sector', 'source_control_play_sector_reloader_state_input.reloader', 'source_control_play_sector_reloader_state_input.context', 'source_control_play_sector_reloader_state_result.ops', 'source_control_play_sector_reloader_state_result.clear_save', 'source_control_play_sector_reloader_state_result.branch', 'source_control_play_sector_reloader_state_result.sector_save', 'source_control_play_sector_reloader_state_result.returned_early']


class C08ControlPlaySectorReloaderTests(unittest.TestCase):
    def test_c08_control_play_sector_reloader_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.playSector(Sector,Sector,WorldReloader)', ledger['N2838']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2838']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_play_sector_reloader_state', ledger['N2838']['godot_owner'])
        self.assertIn('/root/C08ControlPlaySectorReloaderProof', ledger['N2838']['runtime_proof'])
        for name in ['test_c08_control_play_sector_reloader_registration', 'test_all_c08_control_play_sector_reloader_input_evidence_is_exact', 'test_control_play_sector_reloader_state', 'test_reference_graph_and_actual_c08_control_play_sector_reloader']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2838']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_sector_reloader_state'))
        self.assertTrue(ledger['N2838']['deferred_exprs'])

    def test_all_c08_control_play_sector_reloader_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_sector_reloader_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2838']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_play_sector_reloader_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_control_play_sector_reloader_state(origin: Variant, sector: Dictionary, reloader: Variant, context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('static func source_control_play_sector_state('), state.index('source_control_play_sector_reloader_state('))
        self.assertLess(state.index('source_control_play_sector_reloader_state('), state.index('static func source_control_play_new_sector_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_play_sector_reloader(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlPlaySectorReloaderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_PLAY_SECTOR_RELOADER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

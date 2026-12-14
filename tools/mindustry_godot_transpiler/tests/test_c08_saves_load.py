import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesLoadProof.gd'

PROOF_KEYS = ['saves_load_ops', 'saves_load_backup_invalid_skip', 'saves_load_future_throw_skip', 'saves_load_last_sector', 'saves_load_preset_remap', 'saves_load_warn_two_saves', 'saves_load_keys', 'saves_load_repeatable']

EXPECTED_EXPRS = ['        saves.clear();', '        saveDirectory.walk(file -> {', '            if(!file.name().contains("backup") && SaveIO.isSaveValid(file)){', '                    slot.meta = SaveIO.getMeta(file);', '                saves.add(future.get());', '        clearOldMegabaseSectors();', '        lastSectorSave = saves.find(s -> s.isSector() && s.getName().equals(Core.settings.getString("last-sector-save", "<none>")));', '        for(SaveSlot slot : saves){', '            if(slot.getSector() != null){', '                String name = slot.meta.tags.get("sectorPreset");', '                if(name != null){', '                    if(!name.isEmpty()){ //if this save had a preset defined...', '                        SectorPreset preset = content.sector(name);', '                        if(preset != null && preset.sector != sector && preset.requireUnlock){', '                            remapTarget = preset.sector;', '                    SectorPreset target = content.sectors().find(s -> s.planet == sector.planet && s.originalPosition == sector.id);', '                    if(target != null && target.sector != sector && target.requireUnlock){ //there is indeed a sector preset that used to have this ID, and it needs remapping!', '                        remapTarget = target.sector;', '                if(remapTarget != null){', '                    if(!slot.file.equals(getSectorFile(remapTarget))){', '                        Log.info("Remapping sector: @ -> @ (@)", sector.id, remapTarget.id, remapTarget.preset);', '                            SectorInfo info = Core.settings.getJson(sector.planet.name + "-s-" + sector.id + "-info", SectorInfo.class, SectorInfo::new);', '                            Fi tmpRemapFile = saveDirectory.child("remap_" + sector.planet.name + "_" + sector.id + "." + saveExtension);', '                            slot.file.moveTo(tmpRemapFile);', '                            remaps.add(new Remap(slot, tmpRemapFile, sector, info, getSectorFile(remapTarget), remapTarget));', '                            remapped.add(remapTarget);', '                            Log.err("Failed to move sector files when remapping: " + sector.id + " -> " + remapTarget.id, e);', '                    remapTarget.save = slot;', '                    slot.meta.rules.sector = remapTarget;', '                    if(sector.save != null){', '                        Log.warn("Sector @ has two corresponding saves: @ and @", sector, sector.save.file, slot.file);', '                    sector.save = slot;', '        for(var remap : remaps){', '            if(remap.sourceSector.planet == Planets.serpulo) Vars.hadSerpuloRemaps = true;', '            Core.settings.putJson(remapTarget.planet.name + "-s-" + remapTarget.id + "-info", remap.sourceInfo);', '            remapTarget.loadInfo();', '            remapTarget.save = remap.slot;', '                remap.sourceFile.moveTo(remap.destFile);', '                remap.slot.file = remap.destFile;', '                Log.err("Failed to move back sector files when remapping: " + remap.sourceSector.id + " -> " + remapTarget.id, e);', '            if(!remapped.contains(remap.sourceSector)){', '                remap.sourceSector.clearInfo();']

INPUT_SYMBOLS = ['source_saves_load_state_input.files', 'source_saves_load_state_input.last_sector_setting', 'source_saves_load_state_input.save_extension', 'source_saves_load_state_result.ops', 'source_saves_load_state_result.saves', 'source_saves_load_state_result.last_sector_save', 'source_saves_load_state_result.remaps', 'source_saves_load_state_result.had_serpulo_remaps']


class C08SavesLoadTests(unittest.TestCase):
    def test_c08_saves_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.load()', ledger['N2777']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2777']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_load_state', ledger['N2777']['godot_owner'])
        self.assertIn('/root/C08SavesLoadProof', ledger['N2777']['runtime_proof'])
        for name in ['test_c08_saves_load_registration', 'test_all_c08_saves_load_input_evidence_is_exact', 'test_saves_load_state', 'test_reference_graph_and_actual_c08_saves_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2777']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_load_state'))
        self.assertTrue(ledger['N2777']['deferred_exprs'])

    def test_all_c08_saves_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2777']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_saves_load_state(files: Array, last_sector_setting: String, save_extension: String) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_saves_load_state("),
            state.index("static func source_saves_clear_old_megabase_sectors_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

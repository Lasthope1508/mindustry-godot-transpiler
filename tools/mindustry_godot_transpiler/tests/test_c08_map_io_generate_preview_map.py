import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIOGeneratePreviewMapProof.gd'

PROOF_KEYS = ['preview_map_resets_spawns_teams', 'preview_map_unknown_version_throws', 'preview_map_region_ops_version12', 'preview_map_create_overlay_spawn', 'preview_map_set_block_wall_shade', 'preview_map_building_team_core', 'preview_map_tile_data_branches', 'preview_map_draw_dispose_finally']

EXPECTED_EXPRS = ['    public static Pixmap generatePreview(Map map) throws IOException{', '        map.spawns = 0;', '        map.teams.clear();', '            SaveIO.readHeader(stream);', '            if(ver == null) throw new IOException("Unknown save version: " + version + ". Are you trying to load a save from a newer version?");', '            if(ver.version >= 12) ver.skipChunk(stream);', '            if(ver.version == 11) ver.skipChunk(stream);', '                    if(content.block(overlayID) == Blocks.spawn){', '                        map.spawns ++;', '            floors.draw(walls, true);', '            walls.dispose();', '            content.setTemporaryMapper(null);', 'public class MapIO{']


class C08MapIoGeneratePreviewMapTests(unittest.TestCase):
    def test_c08_map_io_generate_preview_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapIO.generatePreview(Map) is one of the two MapIO preview/readImage
        # methods of N2773 (research C8-37 SLOT-C3, Tier C,
        # canonical-only). Pixmap-frame confirmed by main
        # thread at numbering 2026-12-14 (B4 N2761 precedent).
        self.assertIn('MapIO.generatePreview(Map)', ledger['N2773']['java_method'])
        for symbol_name in ['source_map_io_generate_preview_map_state_input.width', 'source_map_io_generate_preview_map_state_input.height', 'source_map_io_generate_preview_map_state_input.version', 'source_map_io_generate_preview_map_state_input.save_writer_present', 'source_map_io_generate_preview_map_state_input.events', 'source_map_io_generate_preview_map_state_result.throws', 'source_map_io_generate_preview_map_state_result.message', 'source_map_io_generate_preview_map_state_result.ops', 'source_map_io_generate_preview_map_state_result.spawns', 'source_map_io_generate_preview_map_state_result.teams', 'source_map_io_generate_preview_map_state_result.pixmap']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2773']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_map_io_generate_preview_map_state', ledger['N2773']['godot_owner'])
        self.assertIn('/root/C08MapIOGeneratePreviewMapProof', ledger['N2773']['runtime_proof'])
        for name in ['test_c08_map_io_generate_preview_map_registration', 'test_all_c08_map_io_generate_preview_map_input_evidence_is_exact', 'test_map_io_generate_preview_map_state', 'test_reference_graph_and_actual_c08_map_io_generate_preview_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2773']['tests'])
        for symbol_name in ['source_map_io_generate_preview_map_state_input.width', 'source_map_io_generate_preview_map_state_input.height', 'source_map_io_generate_preview_map_state_input.version', 'source_map_io_generate_preview_map_state_input.save_writer_present', 'source_map_io_generate_preview_map_state_input.events', 'source_map_io_generate_preview_map_state_result.throws', 'source_map_io_generate_preview_map_state_result.message', 'source_map_io_generate_preview_map_state_result.ops', 'source_map_io_generate_preview_map_state_result.spawns', 'source_map_io_generate_preview_map_state_result.teams', 'source_map_io_generate_preview_map_state_result.pixmap']:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTypeIOState.source_map_io_generate_preview_map_state'))
        self.assertTrue(ledger['N2773']['deferred_exprs'])

    def test_all_c08_map_io_generate_preview_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_io_generate_preview_map_state_input.width', 'source_map_io_generate_preview_map_state_input.height', 'source_map_io_generate_preview_map_state_input.version', 'source_map_io_generate_preview_map_state_input.save_writer_present', 'source_map_io_generate_preview_map_state_input.events', 'source_map_io_generate_preview_map_state_result.throws', 'source_map_io_generate_preview_map_state_result.message', 'source_map_io_generate_preview_map_state_result.ops', 'source_map_io_generate_preview_map_state_result.spawns', 'source_map_io_generate_preview_map_state_result.teams', 'source_map_io_generate_preview_map_state_result.pixmap']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_generate_preview_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2773']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_generate_preview_map_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # GD home SourceTypeIOState.gd by stem convention
        # (map_io_* stems live there, N2761 precedent;
        # draft said SourceMapState -- deviation), Java order.
        self.assertIn('static func source_map_io_generate_preview_map_state(width: int, height: int, version: int, save_writer_present: bool, events: Array) -> Dictionary:', type_io_state)
        self.assertLess(type_io_state.index('static func source_map_io_load_map_context_state'), type_io_state.index('static func source_map_io_generate_preview_map_state'))
        self.assertLess(type_io_state.index('static func source_map_io_generate_preview_map_state'), type_io_state.index('static func source_map_io_generate_preview_tiles_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_generate_preview_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIOGeneratePreviewMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_GENERATE_PREVIEW_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

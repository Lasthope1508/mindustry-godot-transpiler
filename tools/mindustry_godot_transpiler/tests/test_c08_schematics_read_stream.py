import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsReadStreamProof.gd'

PROOF_KEYS = ['schematics_read_stream_header_throw', 'schematics_read_stream_version_throw', 'schematics_read_stream_size_limit', 'schematics_read_stream_air_fallback_skip', 'schematics_read_stream_labels_ignored', 'schematics_read_stream_content_map_mapper', 'schematics_read_stream_ver0_map_config', 'schematics_read_stream_keys']

EXPECTED_EXPRS = ['    public static Schematic read(InputStream input) throws IOException{', '            if(input.read() != b){', '                throw new IOException("Not a schematic file (missing header).");', '        int ver = input.read();', '        if(ver > version) throw new IOException("Unknown version: " + ver + " (are you trying to load a schematic from a newer version of the game?)");', '            short width = stream.readShort(), height = stream.readShort();', '            if(limitSchematicSize && (width > 128 || height > 128)) throw new IOException("Invalid schematic: Too large (max possible size is 128x128)");', '            int tags = stream.readUnsignedByte();', '            if(map.containsKey("contentMap")){', '                labels = JsonIO.read(String[].class, map.get("labels", "[]"));', '            }catch(Exception ignored){}', '                blocks.put(i, block == null || block instanceof LegacyBlock ? Blocks.air : block);', '            int total = stream.readInt();', '            if(limitSchematicSize && total > 128 * 128) throw new IOException("Invalid schematic: Too many blocks.");', '                Block block = blocks.get(stream.readByte());', '                Object config = ver == 0 ? mapConfig(block, stream.readInt(), position) : TypeIO.readObject(read, false, mapper);', '                if(block != Blocks.air){', '            if(labels != null) out.labels.addAll(labels);']

INPUT_SYMBOLS = ['source_schematics_read_stream_state_input.header_reads', 'source_schematics_read_stream_state_input.version_read', 'source_schematics_read_stream_state_input.limit_schematic_size', 'source_schematics_read_stream_state_input.width', 'source_schematics_read_stream_state_input.height', 'source_schematics_read_stream_state_input.tag_pairs', 'source_schematics_read_stream_state_input.labels_result', 'source_schematics_read_stream_state_input.labels_throws', 'source_schematics_read_stream_state_input.block_entries', 'source_schematics_read_stream_state_input.total', 'source_schematics_read_stream_state_input.tile_entries', 'source_schematics_read_stream_state_result.schematic', 'source_schematics_read_stream_state_result.ops', 'source_schematics_read_stream_state_result.throws', 'source_schematics_read_stream_state_result.message', 'source_schematics_read_stream_state_result.version', 'source_schematics_read_stream_state_result.mapper_present']


class C08SchematicsReadStreamTests(unittest.TestCase):
    def test_c08_schematics_read_stream_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.read(InputStream)', ledger['N2826']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2826']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_read_stream_state', ledger['N2826']['godot_owner'])
        self.assertIn('/root/C08SchematicsReadStreamProof', ledger['N2826']['runtime_proof'])
        for name in ['test_c08_schematics_read_stream_registration', 'test_all_c08_schematics_read_stream_input_evidence_is_exact', 'test_schematics_read_stream_state', 'test_reference_graph_and_actual_c08_schematics_read_stream']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2826']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_read_stream_state'))
        self.assertTrue(ledger['N2826']['deferred_exprs'])

    def test_all_c08_schematics_read_stream_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_read_stream_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2826']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_read_stream_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_read_stream_state(header_reads: Array, version_read: int, limit_schematic_size: bool, width: int, height: int, tag_pairs: Array, labels_result: Variant, labels_throws: bool, block_entries: Array, total: int, tile_entries: Array) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_schematics_read_file_state("),
            state.index("static func source_schematics_read_stream_state("),
        )
        self.assertLess(
            state.index("static func source_schematics_read_stream_state("),
            state.index("static func source_schematics_write_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_read_stream(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsReadStreamProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_READ_STREAM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

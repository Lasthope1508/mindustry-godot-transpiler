import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsWriteStreamProof.gd'

PROOF_KEYS = ['schematics_write_stream_header_version', 'schematics_write_stream_tags_mutated', 'schematics_write_stream_content_map', 'schematics_write_stream_blocks_ordered_dedupe', 'schematics_write_stream_pack_signed', 'schematics_write_stream_byte_narrow', 'schematics_write_stream_throw_no_mutation', 'schematics_write_stream_keys']

EXPECTED_EXPRS = ['    public static void write(Schematic schematic, OutputStream output) throws IOException{', '        output.write(header);', '        output.write(version);', '        try(DataOutputStream stream = new DataOutputStream(new DeflaterOutputStream(output))){', '            stream.writeShort(schematic.width);', '            schematic.tags.put("labels", JsonIO.write(schematic.labels.toArray(String.class)));', '                if(tile.config instanceof MappableContent c){', '            schematic.tags.put("contentMap", JsonIO.write(contentMap));', '            stream.writeByte(schematic.tags.size);', '            schematic.tiles.each(t -> blocks.add(t.block));', '            stream.writeByte(blocks.size);', '            stream.writeInt(schematic.tiles.size);', '                stream.writeByte(blocks.orderedItems().indexOf(tile.block));', '                stream.writeInt(Point2.pack(tile.x, tile.y));', '                stream.writeByte(tile.rotation);']

INPUT_SYMBOLS = ['source_schematics_write_stream_state_input.schematic', 'source_schematics_write_stream_state_input.output', 'source_schematics_write_stream_state_input.write_throws', 'source_schematics_write_stream_state_input.io_message', 'source_schematics_write_stream_state_result.ops', 'source_schematics_write_stream_state_result.tags', 'source_schematics_write_stream_state_result.blocks', 'source_schematics_write_stream_state_result.content_map', 'source_schematics_write_stream_state_result.throws', 'source_schematics_write_stream_state_result.message']


class C08SchematicsWriteStreamTests(unittest.TestCase):
    def test_c08_schematics_write_stream_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.write(Schematic, OutputStream)', ledger['N2826']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2826']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_write_stream_state', ledger['N2826']['godot_owner'])
        self.assertIn('/root/C08SchematicsWriteStreamProof', ledger['N2826']['runtime_proof'])
        for name in ['test_c08_schematics_write_stream_registration', 'test_all_c08_schematics_write_stream_input_evidence_is_exact', 'test_schematics_write_stream_state', 'test_reference_graph_and_actual_c08_schematics_write_stream']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2826']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_write_stream_state'))
        self.assertTrue(ledger['N2826']['deferred_exprs'])

    def test_all_c08_schematics_write_stream_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_write_stream_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2826']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_write_stream_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_write_stream_state(schematic: Dictionary, output: Variant, write_throws: bool, io_message: String) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_schematics_write_state("),
            state.index("static func source_schematics_write_stream_state("),
        )
        self.assertLess(
            state.index("static func source_schematics_write_stream_state("),
            state.index("static func source_schematics_map_config_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_write_stream(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsWriteStreamProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_WRITE_STREAM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

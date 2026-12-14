import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIOCreateMapProof.gd'

PROOF_KEYS = ['create_map_descriptor_fields', 'create_map_tags_identity', 'create_map_width_height_parsed', 'create_map_missing_tags_default_zero', 'create_map_invalid_tag_default_zero', 'create_map_unknown_version_throws', 'create_map_unknown_version_message', 'create_map_custom_flag_passthrough']

EXPECTED_EXPRS = ['    public static Map createMap(Fi file, boolean custom) throws IOException{', '            SaveIO.readHeader(stream);', '            int version = stream.readInt();', '            if(ver == null) throw new IOException("Unknown save version: " + version + ". Are you trying to load a save from a newer version?");', '            return new Map(file, tags.getInt("width"), tags.getInt("height"), tags, custom, version, Version.build);', 'public class MapIO{']


class C08MapIoCreateMapTests(unittest.TestCase):
    def test_c08_map_io_create_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapIO.createMap(Fi, boolean) (MapIO.java:37-47) is one of
        # the six MapIO map/pixmap methods of N2761
        # (research C8-37 SLOT-B4, Tier B, canonical-only).
        # Frame: header/version/tags descriptor -- stream reads precomputed (version int, save-writer presence, meta tags Dictionary, Version.build); GD builds the unknown-version throw message verbatim and parses width/height from tags with StringMap.getInt semantics (missing/invalid -> 0). Map descriptor keeps tags by identity.
        self.assertIn(
            'MapIO.createMap(Fi, boolean)',
            ledger['N2761']['java_method'],
        )
        for symbol_name in ['source_map_io_create_map_state_input.file', 'source_map_io_create_map_state_input.custom', 'source_map_io_create_map_state_input.version', 'source_map_io_create_map_state_input.save_writer_present', 'source_map_io_create_map_state_input.tags', 'source_map_io_create_map_state_input.build', 'source_map_io_create_map_state_result.throws', 'source_map_io_create_map_state_result.message', 'source_map_io_create_map_state_result.map']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2761']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_map_io_create_map_state',
            ledger['N2761']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapIOCreateMapProof',
            ledger['N2761']['runtime_proof'],
        )
        for name in ['test_c08_map_io_create_map_registration', 'test_all_c08_map_io_create_map_input_evidence_is_exact', 'test_map_io_create_map_state', 'test_reference_graph_and_actual_c08_map_io_create_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2761']['tests'])
        for symbol_name in ['source_map_io_create_map_state_input.file', 'source_map_io_create_map_state_input.custom', 'source_map_io_create_map_state_input.version', 'source_map_io_create_map_state_input.save_writer_present', 'source_map_io_create_map_state_input.tags', 'source_map_io_create_map_state_input.build', 'source_map_io_create_map_state_result.throws', 'source_map_io_create_map_state_result.message', 'source_map_io_create_map_state_result.map']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_create_map_state'))
        self.assertTrue(ledger['N2761']['deferred_exprs'])

    def test_all_c08_map_io_create_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_io_create_map_state_input.file', 'source_map_io_create_map_state_input.custom', 'source_map_io_create_map_state_input.version', 'source_map_io_create_map_state_input.save_writer_present', 'source_map_io_create_map_state_input.tags', 'source_map_io_create_map_state_input.build', 'source_map_io_create_map_state_result.throws', 'source_map_io_create_map_state_result.message', 'source_map_io_create_map_state_result.map']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_create_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2761']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_create_map_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # GD home SourceTypeIOState.gd by stem convention
        # (existing map_io_* stems live there), Java order
        # around isImage/colorFor.
        self.assertIn('static func source_map_io_create_map_state(file: String, custom: bool, version: int, save_writer_present: bool, tags: Dictionary, build: int) -> Dictionary:', type_io_state)
        self.assertLess(type_io_state.index('static func source_map_io_is_image_state'), type_io_state.index('static func source_map_io_create_map_state'))
        self.assertLess(type_io_state.index('static func source_map_io_create_map_state'), type_io_state.index('static func source_map_io_write_map_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_create_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIOCreateMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_CREATE_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

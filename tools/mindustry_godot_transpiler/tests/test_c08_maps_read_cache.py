import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsReadCacheProof.gd'

PROOF_KEYS = ['open_read_buffer', 'version_discarded', 'spawns_assigned', 'teamsize_signed', 'negative_teamsize_none', 'teams_added_order', 'throw_still_closes', 'throw_propagates']

EXPECTED_EXPRS = ['    private void readCache(Map map) throws IOException{', '        try(DataInputStream stream = new DataInputStream(map.cacheFile().read(Streams.defaultBufferSize))){', '            stream.read(); //version', '            map.spawns = stream.readInt();', '            int teamsize = stream.readByte();', '            for(int i = 0; i < teamsize; i++){', '                map.teams.add(stream.read());']

INPUT_SYMBOLS = ['source_maps_read_cache_state_input.cache_file', 'source_maps_read_cache_state_input.version_byte', 'source_maps_read_cache_state_input.spawns', 'source_maps_read_cache_state_input.teamsize_byte', 'source_maps_read_cache_state_input.team_bytes', 'source_maps_read_cache_state_input.throws_at', 'source_maps_read_cache_state_input.error', 'source_maps_read_cache_state_result.ops', 'source_maps_read_cache_state_result.spawns', 'source_maps_read_cache_state_result.teamsize', 'source_maps_read_cache_state_result.teams', 'source_maps_read_cache_state_result.thrown', 'source_maps_read_cache_state_result.error', 'source_maps_read_cache_state_result.completed', 'source_maps_read_cache_state_result.stream_closed']


class C08MapsReadCacheTests(unittest.TestCase):
    def test_c08_maps_read_cache_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.readCache(Map)', ledger['N2784']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2784']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_read_cache_state', ledger['N2784']['godot_owner'])
        self.assertIn('/root/C08MapsReadCacheProof', ledger['N2784']['runtime_proof'])
        for name in ['test_c08_maps_read_cache_registration', 'test_all_c08_maps_read_cache_input_evidence_is_exact', 'test_maps_read_cache_state', 'test_reference_graph_and_actual_c08_maps_read_cache']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2784']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_read_cache_state'))
        self.assertTrue(ledger['N2784']['deferred_exprs'])

    def test_all_c08_maps_read_cache_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_read_cache_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2784']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_read_cache_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_read_cache_state(', state)
        self.assertLess(state.index('static func source_maps_write_cache_state('), state.index('static func source_maps_read_cache_state('))
        self.assertLess(state.index('static func source_maps_read_cache_state('), state.index('static func source_maps_find_file_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_read_cache(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsReadCacheProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_READ_CACHE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

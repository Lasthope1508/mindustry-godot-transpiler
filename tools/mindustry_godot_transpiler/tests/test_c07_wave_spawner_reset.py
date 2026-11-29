import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WAVE_SPAWNER = ROOT / 'godot-mindustry/src/game/SourceWaveSpawnerState.gd'
RESET_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07WaveSpawnerResetProof.gd'

PROOF_KEYS = [
    'empty_world_returns_empty_spawns',
    'non_spawn_tiles_ignored',
    'spawn_tiles_collected_in_order',
    'spawning_always_false',
    'reset_returns_two_keys',
    'all_spawn_world_returns_all',
    'null_overlay_ignored',
    'reset_idempotent_second_call',
]


class C07WaveSpawnerResetTests(unittest.TestCase):
    def test_c07_wave_spawner_reset_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2499']['godot_owner'], 'SourceWaveSpawnerState.source_wave_spawner_reset_state')
        # WaveSpawner.reset() (WaveSpawner.java:217-227):
        #     public void reset(){
        #         spawning = false;
        #         spawns.clear();
        #
        #         for(Tile tile : world.tiles){
        #             if(tile.overlay() == Blocks.spawn){
        #                 spawns.add(tile);
        #             }
        #         }
        #     }
        # `spawning` is the field `private boolean spawning =
        # false;` (WaveSpawner.java:27) and `spawns` is
        # `private Seq<Tile> spawns = new Seq<>(false);` (:26);
        # both are private, so GD takes the world tiles as the
        # Array input and returns the rebuilt state. TRAP:
        # `spawning = false;` is UNCONDITIONAL -- unlike
        # isSpawning() (:213-215), which ANDs `!net.client()`;
        # no client condition is folded into reset. `spawns.clear();`
        # then re-add means NO old spawn tile survives: the output
        # is built from world.tiles alone, so the function takes
        # no old-spawns input. `tile.overlay() == Blocks.spawn`
        # compares by overlay identity; Blocks.spawn is
        # `new SpawnBlock("spawn")` (Blocks.java:193), so GD
        # compares the tile dict's "overlay" name to "spawn"
        # (Tile.overlay() itself is the N1803 bundle, not
        # re-ported here). The Seq<Tile> order is the
        # world.tiles scan order, so the output keeps input
        # order. The WorldLoadEvent / TileOverlayChangeEvent
        # call-sites (:32/:34) are NOT in this slice -- they
        # belong to the event-bus wiring, a later slice.
        self.assertEqual(
            ledger['N2499']['java_method'],
            'WaveSpawner.reset()',
        )
        self.assertEqual(
            ledger['N2499']['source_symbols'],
            [
                'source_wave_spawner_reset_state_input.world_tiles',
                'source_wave_spawner_reset_state_result.spawning',
                'source_wave_spawner_reset_state_result.spawns',
            ],
        )
        for name in ledger['N2499']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/ai/WaveSpawner.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnerState.source_wave_spawner_reset_state'))
        self.assertEqual(ledger['N2499']['runtime_proof'], '/root/C07WaveSpawnerResetProof')
        self.assertEqual(
            ledger['N2499']['tests'],
            [
                'test_c07_wave_spawner_reset_registration',
                'test_all_c07_wave_spawner_reset_input_evidence_is_exact',
                'test_wave_spawner_reset_state',
                'test_reference_graph_and_actual_c07_wave_spawner_reset',
            ],
        )
        self.assertTrue(ledger['N2499']['deferred_exprs'])

    def test_all_c07_wave_spawner_reset_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2499']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnerState.source_wave_spawner_reset_state'))
        slice_sources = {
            'core/src/mindustry/ai/WaveSpawner.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2499']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_wave_spawner_reset_state(self):
        wave_spawner = WAVE_SPAWNER.read_text(encoding='utf-8')
        # WaveSpawner.reset() (WaveSpawner.java:217-227) rebuilds
        # the spawns list from a full world.tiles scan: spawning
        # is set false unconditionally, old spawns are cleared,
        # and only tiles whose overlay is Blocks.spawn are kept,
        # in scan order. GD takes the world tiles as an Array
        # input (each tile a dict with an "overlay" name) and
        # returns {"spawning": false, "spawns": [...]}.
        self.assertIn('static func source_wave_spawner_reset_state(world_tiles: Array) -> Dictionary:', wave_spawner)
        self.assertIn('return {"spawning": false, "spawns": spawns}', wave_spawner)
        # Function order follows Java order: isSpawning()
        # (WaveSpawner.java:213-215) comes right before reset()
        # (:217-227), so source_wave_spawner_reset_state sits
        # right after source_wave_spawner_is_spawning_state in
        # this file (main-thread decision; the file does not
        # strictly follow Java order elsewhere).
        self.assertLess(
            wave_spawner.index('static func source_wave_spawner_is_spawning_state('),
            wave_spawner.index('static func source_wave_spawner_reset_state('),
        )
        self.assertLess(
            wave_spawner.index('static func source_wave_spawner_reset_state('),
            wave_spawner.index('static func source_wave_spawner_get_spawns_state('),
        )
        # The proof drives the pure function with synthetic tile
        # lists (no live tick, no spawner, no world scan): empty
        # world -> empty spawns, non-spawn overlays ignored,
        # spawn tiles kept in scan order, spawning always false
        # (no client condition), exactly 2 result keys, all-spawn
        # world -> all tiles, null/missing overlay ignored, and
        # a second call on the same inputs yields the same value.
        proof = RESET_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_wave_spawner_reset(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07WaveSpawnerResetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_WAVE_SPAWNER_RESET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

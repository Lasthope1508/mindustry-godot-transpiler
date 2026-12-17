import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlUpdateProof.gd'

PROOF_KEYS = ['creates_fog_threads_static', 'build_chunk_wrap', 'ai_team_skipped_units', 'flush_interval_strict', 'dynamic_flush_just_loaded', 'static_notify_short_circuit', 'negative_index_throws', 'short_circuit_flags']

EXPECTED_EXPRS = ['        if(fog == null){', '            fog = new FogData[256];', '        if(state.rules.staticFog && !loadedStatic){', '            pushStaticBlocks(false);', '            updateStatic();', '            loadedStatic = true;', '        if(staticFogThread == null){', '            staticFogThread = new StaticFogThread();', '            staticFogThread.setPriority(Thread.NORM_PRIORITY - 1);', '            staticFogThread.setDaemon(true);', '            staticFogThread.start();', '        if(dynamicFogThread == null){', '            dynamicFogThread = new DynamicFogThread();', '            dynamicFogThread.setPriority(Thread.NORM_PRIORITY - 1);', '            dynamicFogThread.setDaemon(true);', '            dynamicFogThread.start();', '        dynamicEventQueue.clear();', '        if(state.rules.fog && !headless && Groups.build.size() > 0){', '            int size = Groups.build.size();', '            int chunkSize = 5; //fraction of entity list to iterate each frame', '            int chunks = Math.min(chunkSize, size);', '            int iterated = Math.max(1, size / chunks);', '            int steps = 0;', '            int i = lastEntityUpdateIndex % size;', '            while(steps < iterated){', '                Groups.build.index(i).updateFogVisibility();', '            lastEntityUpdateIndex = i;', '            if(!team.team.isOnlyAI()){', '                unitEventQueue.clear();', '                FogData data = fog[team.team.id];', '                if(data == null){', '                    data = fog[team.team.id] = new FogData();', '                    for(var unit : team.units){', '                        int tx = unit.tileX(), ty = unit.tileY(), pos = tx + ty * ww;', '                        if(unit.type.fogRadius <= 0f) continue;', '                        long event = FogEvent.get(tx, ty, (int)unit.type.fogRadius, team.team.id);', '                        unitEventQueue.add(event);', '                        if(unit.lastFogPos != pos){', '                            pushEvent(event, false);', '                            unit.lastFogPos = pos;', '                            data.dynamicUpdated = true;', '                if(data.dynamicUpdated && Time.timeSinceMillis(data.lastDynamicMs) > dynamicUpdateInterval){', '                    data.dynamicUpdated = false;', '                    data.lastDynamicMs = Time.millis();', '                    for(var build : indexer.getFlagged(team.team, BlockFlag.hasFogRadius)){', '                        dynamicEventQueue.add(FogEvent.get(build.tile.x, build.tile.y, Mathf.round(build.fogRadius()), build.team.id));', '                    dynamicEventQueue.addAll(unitEventQueue);', '        if(dynamicEventQueue.size > 0){', '                dynamicEvents.clear();', '                dynamicEvents.addAll(dynamicEventQueue);', '            dynamicEventQueue.clear();', '            if(justLoaded){', '                updateDynamic(new Bits(256));', '                justLoaded = false;', '                notifyDynamic.notify();', '        if(state.rules.staticFog && staticEvents.size > 0 && staticFogThread != null){', '                notifyStatic.notify();']

INPUT_SYMBOLS = ['source_fog_control_update_state_input.context', 'source_fog_control_update_state_result.fog', 'source_fog_control_update_state_result.loaded_static', 'source_fog_control_update_state_result.ops', 'source_fog_control_update_state_result.visited_builds', 'source_fog_control_update_state_result.last_entity_update_index', 'source_fog_control_update_state_result.dynamic_event_queue', 'source_fog_control_update_state_result.dynamic_events', 'source_fog_control_update_state_result.static_events', 'source_fog_control_update_state_result.just_loaded', 'source_fog_control_update_state_result.throws']


class C08FogControlUpdateTests(unittest.TestCase):
    def test_c08_fog_control_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.update()', ledger['N2839']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2839']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_update_state', ledger['N2839']['godot_owner'])
        self.assertIn('/root/C08FogControlUpdateProof', ledger['N2839']['runtime_proof'])
        for name in ['test_c08_fog_control_update_registration', 'test_all_c08_fog_control_update_input_evidence_is_exact', 'test_fog_control_update_state', 'test_reference_graph_and_actual_c08_fog_control_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2839']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameState.source_fog_control_update_state'))
        self.assertTrue(ledger['N2839']['deferred_exprs'])

    def test_all_c08_fog_control_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2839']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_fog_control_update_state(context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('source_fog_control_force_update_state('), state.index('static func source_fog_control_update_state('))
        self.assertLess(state.index('static func source_fog_control_update_state('), state.index('static func source_fog_control_static_thread_run_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

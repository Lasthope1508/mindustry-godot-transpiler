import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerClientSnapshotProof.gd'

PROOF_KEYS = ['early_return', 'invalid_coords', 'mech_boost_gates', 'builder_plans', 'position_ignore', 'move_limit_verify_off', 'verify_correction', 'sync_buffer']

EXPECTED_EXPRS = ['    public static void clientSnapshot(', '        float pointerX, float pointerY,', '        float rotation, float baseRotation,', '        float xVelocity, float yVelocity,', '        boolean boosting, boolean shooting, boolean chatting, boolean building,', '        Block selectedBlock, int selectedRotation, @Nullable Queue<BuildPlan> plans,', '        float viewX, float viewY, float viewWidth, float viewHeight', '        NetConnection con = player.con;', '        if(con == null || snapshotID < con.lastReceivedClientSnapshot) return;', '        if(invalid(x)) x = 0f;', '        if(invalid(y)) y = 0f;', '        if(invalid(xVelocity)) xVelocity = 0f;', '        if(invalid(yVelocity)) yVelocity = 0f;', '        if(invalid(pointerX)) pointerX = 0f;', '        if(invalid(pointerY)) pointerY = 0f;', '        if(invalid(rotation)) rotation = 0f;', '        if(invalid(baseRotation)) baseRotation = 0f;', '        boolean verifyPosition = netServer.admins.isStrict() && headless;', '        if(con.lastReceivedClientTime == 0) con.lastReceivedClientTime = Time.millis() - 16;', '        con.viewWidth = viewWidth;', '        con.viewHeight = viewHeight;', '        if(!player.dead() && player.unit().isFlying() && player.unit() instanceof Mechc){', '        if(!player.dead() && (player.unit().type.flying || !player.unit().type.canBoost)){', '        player.mouseX = pointerX;', '        player.mouseY = pointerY;', '        player.typing = chatting;', '        player.shooting = shooting;', '        player.boosting = boosting;', '        player.selectedBlock = selectedBlock;', '        player.selectedRotation = selectedRotation;', '        @Nullable var unit = player.unit();', '        if(player.isBuilder()){', '            unit.clearBuilding();', '            unit.updateBuilding(building);', '                for(BuildPlan req : plans){', '                    if(req == null) continue;', '                    Tile tile = world.tile(req.x, req.y);', '                    if(tile == null || (!req.breaking && req.block == null)) continue;', '                    if(req.breaking && tile.block() == Blocks.air){', '                    }else if(!req.breaking && tile.block() == req.block && tile.team() != Team.derelict && (!req.block.rotate || (tile.build != null && tile.build.rotation == req.rotation))){', '                    }else if(con.rejectedRequests.contains(r -> r.breaking == req.breaking && r.x == req.x && r.y == req.y)){ //check if request was recently rejected, and skip it if so', '                    }else if(!netServer.admins.allowAction(player, req.breaking ? ActionType.breakBlock : ActionType.placeBlock, tile, action -> { //make sure request is allowed by the server', '                        action.block = req.block;', '                        action.rotation = req.rotation;', '                        action.config = req.config;', '                        Call.removeQueueBlock(player.con, req.x, req.y, req.breaking);', '                        con.rejectedRequests.add(req);', '                    player.unit().plans().addLast(req);', '        con.rejectedRequests.clear();', '            unit.controlWeapons(shooting, shooting);', '            unit.aim(pointerX, pointerY);', '            unit.mineTile = mining;', '            long elapsed = Math.min(Time.timeSinceMillis(con.lastReceivedClientTime), 1500);', '            float maxSpeed = unit.speed();', '            float maxMove = elapsed / 1000f * 60f * maxSpeed * 1.1f;', '            boolean ignorePosition = dead || unit.id != unitID;', '            float newx = unit.x, newy = unit.y;', '            if(!ignorePosition){', '                unit.vel.set(xVelocity, yVelocity).limit(maxSpeed);', '                vector.set(x, y).sub(unit);', '                vector.limit(maxMove);', '                float prevx = unit.x, prevy = unit.y;', '                if(!unit.isFlying()){', '                    unit.move(vector.x, vector.y);', '                    unit.trns(vector.x, vector.y);', '                if(!verifyPosition){', '                    unit.set(prevx, prevy);', '                }else if(!Mathf.within(x, y, newx, newy, correctDist)){', '                    Call.setPosition(player.con, newx, newy); //teleport and correct position when necessary', '            fbuffer.position(0);', '            if(unit instanceof Mechc) fbuffer.put(baseRotation); //base rotation is optional', '            fbuffer.put(rotation); //rotation is always there', '            unit.readSyncManual(fbuffer);', '        con.lastReceivedClientSnapshot = snapshotID;', '        con.lastReceivedClientTime = Time.millis();']

INPUT_SYMBOLS = ['source_net_server_client_snapshot_state_input.player', 'source_net_server_client_snapshot_state_input.snapshot_id', 'source_net_server_client_snapshot_state_input.unit_id', 'source_net_server_client_snapshot_state_input.dead', 'source_net_server_client_snapshot_state_input.x', 'source_net_server_client_snapshot_state_input.y', 'source_net_server_client_snapshot_state_input.pointer_x', 'source_net_server_client_snapshot_state_input.pointer_y', 'source_net_server_client_snapshot_state_input.rotation', 'source_net_server_client_snapshot_state_input.base_rotation', 'source_net_server_client_snapshot_state_input.x_velocity', 'source_net_server_client_snapshot_state_input.y_velocity', 'source_net_server_client_snapshot_state_input.mining', 'source_net_server_client_snapshot_state_input.boosting', 'source_net_server_client_snapshot_state_input.shooting', 'source_net_server_client_snapshot_state_input.chatting', 'source_net_server_client_snapshot_state_input.building', 'source_net_server_client_snapshot_state_input.selected_block', 'source_net_server_client_snapshot_state_input.selected_rotation', 'source_net_server_client_snapshot_state_input.plans', 'source_net_server_client_snapshot_state_input.view_x', 'source_net_server_client_snapshot_state_input.view_y', 'source_net_server_client_snapshot_state_input.view_width', 'source_net_server_client_snapshot_state_input.view_height', 'source_net_server_client_snapshot_state_input.context', 'source_net_server_client_snapshot_state_result.ops', 'source_net_server_client_snapshot_state_result.player', 'source_net_server_client_snapshot_state_result.returned_early', 'source_net_server_client_snapshot_state_result.verify_position', 'source_net_server_client_snapshot_state_result.ignore_position', 'source_net_server_client_snapshot_state_result.buffer', 'source_net_server_client_snapshot_state_result.shooting', 'source_net_server_client_snapshot_state_result.boosting']


class C08NetServerClientSnapshotTests(unittest.TestCase):
    def test_c08_net_server_client_snapshot_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float)', ledger['N2837']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2837']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_client_snapshot_state', ledger['N2837']['godot_owner'])
        self.assertIn('/root/C08NetServerClientSnapshotProof', ledger['N2837']['runtime_proof'])
        for name in ['test_c08_net_server_client_snapshot_registration', 'test_all_c08_net_server_client_snapshot_input_evidence_is_exact', 'test_net_server_client_snapshot_state', 'test_reference_graph_and_actual_c08_net_server_client_snapshot']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2837']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_client_snapshot_state'))
        self.assertTrue(ledger['N2837']['deferred_exprs'])

    def test_all_c08_net_server_client_snapshot_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_client_snapshot_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2837']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_client_snapshot_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_client_snapshot_state(player: Dictionary, snapshot_id: int, unit_id: int, dead: bool, x: float, y: float, pointer_x: float, pointer_y: float, rotation: float, base_rotation: float, x_velocity: float, y_velocity: float, mining: Variant, boosting: bool, shooting: bool, chatting: bool, building: bool, selected_block: Variant, selected_rotation: int, plans: Variant, view_x: float, view_y: float, view_width: float, view_height: float, context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('static func source_net_server_client_plan_snapshot_send_state('), state.index('static func source_net_server_client_snapshot_state('))
        self.assertLess(state.index('static func source_net_server_client_snapshot_state('), state.index('static func source_net_server_admin_request_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_client_snapshot(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerClientSnapshotProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_CLIENT_SNAPSHOT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

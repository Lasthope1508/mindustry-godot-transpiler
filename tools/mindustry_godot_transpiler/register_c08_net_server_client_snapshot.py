"""NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) (N2837, SLOT-C8).

NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) is one of two methods of N2837 (research C8-40 SLOT-C8, canonical-only -- no /type/ source, nothing mirrors). Net Tier A/B on the VM line; not in the 62-method net Tier-C transfer list for the Windows line (grep 0).

Frame: entity/stream-descriptor confirmed by main thread at numbering N2837; entities and callee results are descriptor values, no live entity/stream is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD 5560d0fd (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2837 free. No twin.

GD home per draft stem: SourceNetState.gd in Java order. Canonical-only: no /type/ source, no mirror. Pins: stale snapshot strict <, invalid float zeroing, mech/type shooting-boosting gates, builder plan filter order, elapsed cap 1500 and speed limit, verify restore vs within-strict correction, mech-only base rotation buffer order.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetServer.java'
PROOF = '/root/C08NetServerClientSnapshotProof'
OWNER = 'SourceNetState.source_net_server_client_snapshot_state'
PREFIX = 'source_net_server_client_snapshot_state'
TESTS = ['test_c08_net_server_client_snapshot_registration', 'test_all_c08_net_server_client_snapshot_input_evidence_is_exact', 'test_net_server_client_snapshot_state', 'test_reference_graph_and_actual_c08_net_server_client_snapshot']
SLICE_SOURCES = ['core/src/mindustry/core/NetServer.java']
EXACT_EXPRS = ['    public static void clientSnapshot(', '        float pointerX, float pointerY,', '        float rotation, float baseRotation,', '        float xVelocity, float yVelocity,', '        boolean boosting, boolean shooting, boolean chatting, boolean building,', '        Block selectedBlock, int selectedRotation, @Nullable Queue<BuildPlan> plans,', '        float viewX, float viewY, float viewWidth, float viewHeight', '        NetConnection con = player.con;', '        if(con == null || snapshotID < con.lastReceivedClientSnapshot) return;', '        if(invalid(x)) x = 0f;', '        if(invalid(y)) y = 0f;', '        if(invalid(xVelocity)) xVelocity = 0f;', '        if(invalid(yVelocity)) yVelocity = 0f;', '        if(invalid(pointerX)) pointerX = 0f;', '        if(invalid(pointerY)) pointerY = 0f;', '        if(invalid(rotation)) rotation = 0f;', '        if(invalid(baseRotation)) baseRotation = 0f;', '        boolean verifyPosition = netServer.admins.isStrict() && headless;', '        if(con.lastReceivedClientTime == 0) con.lastReceivedClientTime = Time.millis() - 16;', '        con.viewWidth = viewWidth;', '        con.viewHeight = viewHeight;', '        if(!player.dead() && player.unit().isFlying() && player.unit() instanceof Mechc){', '        if(!player.dead() && (player.unit().type.flying || !player.unit().type.canBoost)){', '        player.mouseX = pointerX;', '        player.mouseY = pointerY;', '        player.typing = chatting;', '        player.shooting = shooting;', '        player.boosting = boosting;', '        player.selectedBlock = selectedBlock;', '        player.selectedRotation = selectedRotation;', '        @Nullable var unit = player.unit();', '        if(player.isBuilder()){', '            unit.clearBuilding();', '            unit.updateBuilding(building);', '                for(BuildPlan req : plans){', '                    if(req == null) continue;', '                    Tile tile = world.tile(req.x, req.y);', '                    if(tile == null || (!req.breaking && req.block == null)) continue;', '                    if(req.breaking && tile.block() == Blocks.air){', '                    }else if(!req.breaking && tile.block() == req.block && tile.team() != Team.derelict && (!req.block.rotate || (tile.build != null && tile.build.rotation == req.rotation))){', '                    }else if(con.rejectedRequests.contains(r -> r.breaking == req.breaking && r.x == req.x && r.y == req.y)){ //check if request was recently rejected, and skip it if so', '                    }else if(!netServer.admins.allowAction(player, req.breaking ? ActionType.breakBlock : ActionType.placeBlock, tile, action -> { //make sure request is allowed by the server', '                        action.block = req.block;', '                        action.rotation = req.rotation;', '                        action.config = req.config;', '                        Call.removeQueueBlock(player.con, req.x, req.y, req.breaking);', '                        con.rejectedRequests.add(req);', '                    player.unit().plans().addLast(req);', '        con.rejectedRequests.clear();', '            unit.controlWeapons(shooting, shooting);', '            unit.aim(pointerX, pointerY);', '            unit.mineTile = mining;', '            long elapsed = Math.min(Time.timeSinceMillis(con.lastReceivedClientTime), 1500);', '            float maxSpeed = unit.speed();', '            float maxMove = elapsed / 1000f * 60f * maxSpeed * 1.1f;', '            boolean ignorePosition = dead || unit.id != unitID;', '            float newx = unit.x, newy = unit.y;', '            if(!ignorePosition){', '                unit.vel.set(xVelocity, yVelocity).limit(maxSpeed);', '                vector.set(x, y).sub(unit);', '                vector.limit(maxMove);', '                float prevx = unit.x, prevy = unit.y;', '                if(!unit.isFlying()){', '                    unit.move(vector.x, vector.y);', '                    unit.trns(vector.x, vector.y);', '                if(!verifyPosition){', '                    unit.set(prevx, prevy);', '                }else if(!Mathf.within(x, y, newx, newy, correctDist)){', '                    Call.setPosition(player.con, newx, newy); //teleport and correct position when necessary', '            fbuffer.position(0);', '            if(unit instanceof Mechc) fbuffer.put(baseRotation); //base rotation is optional', '            fbuffer.put(rotation); //rotation is always there', '            unit.readSyncManual(fbuffer);', '        con.lastReceivedClientSnapshot = snapshotID;', '        con.lastReceivedClientTime = Time.millis();']
JAVA_METHOD = 'NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float)'
JAVA_CLASS = 'mindustry.core.NetServer'
DEFERRED = ['NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) Windows Godot proof -- debt in GOAL.md section 5: the N2837 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) FREE-check: FREE-check 6 steps at HEAD 5560d0fd (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2837 free. No twin.', 'Frame: entity/stream-descriptor confirmed by main thread at numbering N2837; no F1-F6, no twin-register. Net Tier A/B VM line, not in the 62-method net Tier-C Windows transfer list.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceNetState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) live side effects are descriptor values only; no live entity/stream object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'player': a('Dictionary', '        if(con == null || snapshotID < con.lastReceivedClientSnapshot) return;', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field player.'),
        'snapshot_id': a('int', '        int snapshotID,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field snapshot_id.'),
        'unit_id': a('int', '        int unitID,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field unit_id.'),
        'dead': a('bool', '        boolean dead,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field dead.'),
        'x': a('float', '        float x, float y,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field x.'),
        'y': a('float', '        float x, float y,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field y.'),
        'pointer_x': a('float', '        float pointerX, float pointerY,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field pointer_x.'),
        'pointer_y': a('float', '        float pointerX, float pointerY,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field pointer_y.'),
        'rotation': a('float', '        float rotation, float baseRotation,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field rotation.'),
        'base_rotation': a('float', '        float rotation, float baseRotation,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field base_rotation.'),
        'x_velocity': a('float', '        float xVelocity, float yVelocity,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field x_velocity.'),
        'y_velocity': a('float', '        float xVelocity, float yVelocity,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field y_velocity.'),
        'mining': a('Variant', '        Tile mining,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field mining.'),
        'boosting': a('bool', '        boolean boosting, boolean shooting, boolean chatting, boolean building,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field boosting.'),
        'shooting': a('bool', '        boolean boosting, boolean shooting, boolean chatting, boolean building,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field shooting.'),
        'chatting': a('bool', '        boolean boosting, boolean shooting, boolean chatting, boolean building,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field chatting.'),
        'building': a('bool', '        boolean boosting, boolean shooting, boolean chatting, boolean building,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field building.'),
        'selected_block': a('Variant', '        Block selectedBlock, int selectedRotation, @Nullable Queue<BuildPlan> plans,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field selected_block.'),
        'selected_rotation': a('int', '        Block selectedBlock, int selectedRotation, @Nullable Queue<BuildPlan> plans,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field selected_rotation.'),
        'plans': a('Variant', '        Block selectedBlock, int selectedRotation, @Nullable Queue<BuildPlan> plans,', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field plans.'),
        'view_x': a('float', '        float viewX, float viewY, float viewWidth, float viewHeight', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field view_x.'),
        'view_y': a('float', '        float viewX, float viewY, float viewWidth, float viewHeight', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field view_y.'),
        'view_width': a('float', '        float viewX, float viewY, float viewWidth, float viewHeight', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field view_width.'),
        'view_height': a('float', '        float viewX, float viewY, float viewWidth, float viewHeight', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field view_height.'),
        'context': a('Dictionary', '        boolean verifyPosition = netServer.admins.isStrict() && headless;', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field context.'),
    }
    method_outputs = {
        'ops': a('Array', '        NetConnection con = player.con;', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field ops.'),
        'player': a('Dictionary', '        if(con == null || snapshotID < con.lastReceivedClientSnapshot) return;', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field player.'),
        'returned_early': a('bool', '        if(con == null || snapshotID < con.lastReceivedClientSnapshot) return;', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field returned_early.'),
        'verify_position': a('bool', '        boolean verifyPosition = netServer.admins.isStrict() && headless;', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field verify_position.'),
        'ignore_position': a('bool', '                unit.vel.set(xVelocity, yVelocity).limit(maxSpeed);', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field ignore_position.'),
        'buffer': a('Array', '            //write sync data to the buffer', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field buffer.'),
        'shooting': a('bool', '            shooting = false;', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field shooting.'),
        'boosting': a('bool', '            boosting = false;', 'Source-backed NetServer.clientSnapshot(Player,int,int,boolean,float,float,float,float,float,float,float,float,Tile,boolean,boolean,boolean,boolean,Block,int,Queue<BuildPlan>,float,float,float,float) field boosting.'),
    }
    return method_inputs, method_outputs


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def verify():
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    method_inputs, method_outputs = definitions()
    entries = [('N2837', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2837', {})
    source_symbols.upsert_source_slice(GODOT, 'N2837', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))
    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()

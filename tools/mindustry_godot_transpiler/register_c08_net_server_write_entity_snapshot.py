"""NetServer.writeEntitySnapshot(Player) (N2836, SLOT-B16).

NetServer.writeEntitySnapshot(Player) is one of five methods of N2836 (research C8-40 SLOT-B16, canonical-only -- no /type/ source, nothing mirrors). Net Tier A/B on the VM line; not in the 62-method net Tier-C transfer list for the Windows line.

Frame: stream/entity-descriptor confirmed by main thread at numbering N2836 (precedent B20-B21 C8-39); stream sizes and callee results are descriptor values, no live stream/entity is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD e7428e5c (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit (bare sync hits only NetClient.sync N2814, a different method; its generic decl line is not claimed), distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit (sync_building is a different stem), planned files absent, GD symbol 0-hit, N2836 free. No twin.

GD home per draft stem: SourceNetState.gd in Java order. Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetServer.java'
PROOF = '/root/C08NetServerWriteEntitySnapshotProof'
OWNER = 'SourceNetState.source_net_server_write_entity_snapshot_state'
PREFIX = 'source_net_server_write_entity_snapshot_state'
TESTS = ['test_c08_net_server_write_entity_snapshot_registration', 'test_all_c08_net_server_write_entity_snapshot_input_evidence_is_exact', 'test_net_server_write_entity_snapshot_state', 'test_reference_graph_and_actual_c08_net_server_write_entity_snapshot']
SLICE_SOURCES = ['core/src/mindustry/core/NetServer.java']
EXACT_EXPRS = ['    public void writeEntitySnapshot(Player player) throws IOException{', '        byte tps = (byte)Math.min(Core.graphics.getFramesPerSecond(), 255);', '        int activeTeams = (byte)state.teams.present.count(t -> t.cores.size > 0);', '        dataStream.writeByte(activeTeams);', '        for(TeamData data : state.teams.present){', '            if(data.cores.size > 0){', '                dataStream.writeByte(data.team.id);', '                data.cores.first().items.write(dataWrites);', '        dataStream.close();', '        Call.stateSnapshot(player.con, state.wavetime, state.wave, state.enemies, state.isPaused(), state.gameOver,', '        universe.seconds(), tps, GlobalVars.rand.seed0, GlobalVars.rand.seed1, syncStream.toByteArray());', '        for(Syncc entity : Groups.sync){', '            //TODO write to special list', '            if(entity.isSyncHidden(player)){', '            //write all entities now', '            dataStream.writeInt(entity.id()); //write id', '            dataStream.writeByte(entity.classId() & 0xFF); //write type ID', '            entity.writeSync(dataStreamWrites); //write entity itself', '            if(syncStream.size() > maxSnapshotSize){', '                dataStream.close();', '                Call.entitySnapshot(player.con, (short)sent, syncStream.toByteArray());', '                sent = 0;', '        if(sent > 0){', '        if(hiddenIds.size > 0){']
JAVA_METHOD = 'NetServer.writeEntitySnapshot(Player)'
JAVA_CLASS = 'mindustry.core.NetServer'
DEFERRED = ['NetServer.writeEntitySnapshot(Player) Windows Godot proof -- debt in GOAL.md section 5: the N2836 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetServer.writeEntitySnapshot(Player) FREE-check: FREE-check 6 steps at HEAD e7428e5c (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2836 free. No twin.', 'Frame: stream/entity-descriptor confirmed by main thread at numbering N2836 (precedent B20-B21 C8-39); no F1-F6, no twin-register. Net Tier A/B VM line, not in the 62-method net Tier-C Windows transfer list.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceNetState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'NetServer.writeEntitySnapshot(Player) live side effects are descriptor values only; no live stream/entity object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'player': a('Variant', '    public void writeEntitySnapshot(Player player) throws IOException{', 'Source-backed NetServer.writeEntitySnapshot(Player) field player.'),
        'fps': a('int', '        byte tps = (byte)Math.min(Core.graphics.getFramesPerSecond(), 255);', 'Source-backed NetServer.writeEntitySnapshot(Player) field fps.'),
        'teams': a('Array', '        for(TeamData data : state.teams.present){', 'Source-backed NetServer.writeEntitySnapshot(Player) field teams.'),
        'wavetime': a('float', '        Call.stateSnapshot(player.con, state.wavetime, state.wave, state.enemies, state.isPaused(), state.gameOver,', 'Source-backed NetServer.writeEntitySnapshot(Player) field wavetime.'),
        'wave': a('int', '        Call.stateSnapshot(player.con, state.wavetime, state.wave, state.enemies, state.isPaused(), state.gameOver,', 'Source-backed NetServer.writeEntitySnapshot(Player) field wave.'),
        'enemies': a('int', '        Call.stateSnapshot(player.con, state.wavetime, state.wave, state.enemies, state.isPaused(), state.gameOver,', 'Source-backed NetServer.writeEntitySnapshot(Player) field enemies.'),
        'paused': a('bool', '        Call.stateSnapshot(player.con, state.wavetime, state.wave, state.enemies, state.isPaused(), state.gameOver,', 'Source-backed NetServer.writeEntitySnapshot(Player) field paused.'),
        'game_over': a('bool', '        Call.stateSnapshot(player.con, state.wavetime, state.wave, state.enemies, state.isPaused(), state.gameOver,', 'Source-backed NetServer.writeEntitySnapshot(Player) field game_over.'),
        'universe_seconds': a('int', '        universe.seconds(), tps, GlobalVars.rand.seed0, GlobalVars.rand.seed1, syncStream.toByteArray());', 'Source-backed NetServer.writeEntitySnapshot(Player) field universe_seconds.'),
        'seed0': a('int', '        universe.seconds(), tps, GlobalVars.rand.seed0, GlobalVars.rand.seed1, syncStream.toByteArray());', 'Source-backed NetServer.writeEntitySnapshot(Player) field seed0.'),
        'seed1': a('int', '        universe.seconds(), tps, GlobalVars.rand.seed0, GlobalVars.rand.seed1, syncStream.toByteArray());', 'Source-backed NetServer.writeEntitySnapshot(Player) field seed1.'),
        'state_stream_size': a('int', '        universe.seconds(), tps, GlobalVars.rand.seed0, GlobalVars.rand.seed1, syncStream.toByteArray());', 'Source-backed NetServer.writeEntitySnapshot(Player) field state_stream_size.'),
        'entities': a('Array', '        for(Syncc entity : Groups.sync){', 'Source-backed NetServer.writeEntitySnapshot(Player) field entities.'),
        'snapshots_sent': a('int', '        player.con.snapshotsSent++;', 'Source-backed NetServer.writeEntitySnapshot(Player) field snapshots_sent.'),
    }
    method_outputs = {
        'ops': a('Array', '            if(syncStream.size() > maxSnapshotSize){', 'Source-backed NetServer.writeEntitySnapshot(Player) field ops.'),
        'tps': a('int', '        byte tps = (byte)Math.min(Core.graphics.getFramesPerSecond(), 255);', 'Source-backed NetServer.writeEntitySnapshot(Player) field tps.'),
        'active_teams': a('int', '        int activeTeams = (byte)state.teams.present.count(t -> t.cores.size > 0);', 'Source-backed NetServer.writeEntitySnapshot(Player) field active_teams.'),
        'hidden_ids': a('Array', '        hiddenIds.clear();', 'Source-backed NetServer.writeEntitySnapshot(Player) field hidden_ids.'),
        'snapshots_sent': a('int', '        player.con.snapshotsSent++;', 'Source-backed NetServer.writeEntitySnapshot(Player) field snapshots_sent.'),
        'sent': a('int', '        hiddenIds.clear();', 'Source-backed NetServer.writeEntitySnapshot(Player) field sent.'),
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
    entries = [('N2836', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2836', {})
    source_symbols.upsert_source_slice(GODOT, 'N2836', dict(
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

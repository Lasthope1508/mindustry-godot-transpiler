"""FogControl.update() (N2839, SLOT-B18).

FogControl.update() is one of six methods of N2839 (research C8-40 SLOT-B18, canonical-only -- no /type/ source, nothing mirrors).

Frame: entity/settings descriptor confirmed by main thread at numbering N2839; thread run() modeled as one descriptor iteration; entities/settings/callee results are descriptor values, no live entity/thread is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD 8de311c0 (2026-12-17): java_method full-form + prefix + bare shorthand (update/run/init only other classes) 0-hit for the six methods, distinctive body lines 0-hit in ledger exact_exprs (generic decl/try/else/save lines owned by other slices excluded, not re-claimed), registry stem_state 0-hit, planned files absent, GD symbols 0-hit, N2839 free. No twin.

GD home per draft stem: SourceGameState.gd in Java order. Canonical-only: no /type/ source, no mirror. Pins: fog/thread creation, static force-update once, build chunk min(5,size)/max(1,size/chunks) wrap, AI teams skipped, unit radius trunc and lastFogPos gate, flush only dynamicUpdated and timeSince>40 strict, dynamic queue copy/clear and justLoaded cleared only on flush, static notify short-circuit, negative start index throws.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/FogControl.java'
PROOF = '/root/C08FogControlUpdateProof'
OWNER = 'SourceGameState.source_fog_control_update_state'
PREFIX = 'source_fog_control_update_state'
TESTS = ['test_c08_fog_control_update_registration', 'test_all_c08_fog_control_update_input_evidence_is_exact', 'test_fog_control_update_state', 'test_reference_graph_and_actual_c08_fog_control_update']
SLICE_SOURCES = ['core/src/mindustry/game/FogControl.java']
EXACT_EXPRS = ['        if(fog == null){', '            fog = new FogData[256];', '        if(state.rules.staticFog && !loadedStatic){', '            pushStaticBlocks(false);', '            updateStatic();', '            loadedStatic = true;', '        if(staticFogThread == null){', '            staticFogThread = new StaticFogThread();', '            staticFogThread.setPriority(Thread.NORM_PRIORITY - 1);', '            staticFogThread.setDaemon(true);', '            staticFogThread.start();', '        if(dynamicFogThread == null){', '            dynamicFogThread = new DynamicFogThread();', '            dynamicFogThread.setPriority(Thread.NORM_PRIORITY - 1);', '            dynamicFogThread.setDaemon(true);', '            dynamicFogThread.start();', '        dynamicEventQueue.clear();', '        if(state.rules.fog && !headless && Groups.build.size() > 0){', '            int size = Groups.build.size();', '            int chunkSize = 5; //fraction of entity list to iterate each frame', '            int chunks = Math.min(chunkSize, size);', '            int iterated = Math.max(1, size / chunks);', '            int steps = 0;', '            int i = lastEntityUpdateIndex % size;', '            while(steps < iterated){', '                Groups.build.index(i).updateFogVisibility();', '            lastEntityUpdateIndex = i;', '            if(!team.team.isOnlyAI()){', '                unitEventQueue.clear();', '                FogData data = fog[team.team.id];', '                if(data == null){', '                    data = fog[team.team.id] = new FogData();', '                    for(var unit : team.units){', '                        int tx = unit.tileX(), ty = unit.tileY(), pos = tx + ty * ww;', '                        if(unit.type.fogRadius <= 0f) continue;', '                        long event = FogEvent.get(tx, ty, (int)unit.type.fogRadius, team.team.id);', '                        unitEventQueue.add(event);', '                        if(unit.lastFogPos != pos){', '                            pushEvent(event, false);', '                            unit.lastFogPos = pos;', '                            data.dynamicUpdated = true;', '                if(data.dynamicUpdated && Time.timeSinceMillis(data.lastDynamicMs) > dynamicUpdateInterval){', '                    data.dynamicUpdated = false;', '                    data.lastDynamicMs = Time.millis();', '                    for(var build : indexer.getFlagged(team.team, BlockFlag.hasFogRadius)){', '                        dynamicEventQueue.add(FogEvent.get(build.tile.x, build.tile.y, Mathf.round(build.fogRadius()), build.team.id));', '                    dynamicEventQueue.addAll(unitEventQueue);', '        if(dynamicEventQueue.size > 0){', '                dynamicEvents.clear();', '                dynamicEvents.addAll(dynamicEventQueue);', '            dynamicEventQueue.clear();', '            if(justLoaded){', '                updateDynamic(new Bits(256));', '                justLoaded = false;', '                notifyDynamic.notify();', '        if(state.rules.staticFog && staticEvents.size > 0 && staticFogThread != null){', '                notifyStatic.notify();']
JAVA_METHOD = 'FogControl.update()'
JAVA_CLASS = 'mindustry.game.FogControl'
DEFERRED = ['FogControl.update() Windows Godot proof -- debt in GOAL.md section 5: the N2839 proof runs headless on Linux here and waits for a Windows Godot run.', 'FogControl.update() FREE-check: FREE-check 6 steps at HEAD 8de311c0 (2026-12-17): java_method full-form + prefix + bare shorthand (update/run/init only other classes) 0-hit for the six methods, distinctive body lines 0-hit in ledger exact_exprs (generic decl/try/else/save lines owned by other slices excluded, not re-claimed), registry stem_state 0-hit, planned files absent, GD symbols 0-hit, N2839 free. No twin.', 'Frame: entity/settings descriptor confirmed by main thread at numbering N2839; thread run() modeled as one descriptor iteration; entities/settings/callee results are descriptor values, no live entity/thread is ported; no F1-F6, no twin-register. Canonical-only: no /type/ source, no mirror.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceGameState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'FogControl.update() live side effects are descriptor values only; no live entity/thread object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'context': a('Dictionary', '        if(fog == null){', 'Source-backed FogControl.update() field context.')
    }
    method_outputs = {
        'fog': a('Dictionary', '            fog = new FogData[256];', 'Source-backed FogControl.update() field fog.'),
        'loaded_static': a('bool', '            loadedStatic = true;', 'Source-backed FogControl.update() field loaded_static.'),
        'ops': a('Array', '            pushStaticBlocks(false);', 'Source-backed FogControl.update() field ops.'),
        'visited_builds': a('Array', '                Groups.build.index(i).updateFogVisibility();', 'Source-backed FogControl.update() field visited_builds.'),
        'last_entity_update_index': a('int', '            lastEntityUpdateIndex = i;', 'Source-backed FogControl.update() field last_entity_update_index.'),
        'dynamic_event_queue': a('Array', '        dynamicEventQueue.clear();', 'Source-backed FogControl.update() field dynamic_event_queue.'),
        'dynamic_events': a('Array', '                dynamicEvents.addAll(dynamicEventQueue);', 'Source-backed FogControl.update() field dynamic_events.'),
        'static_events': a('Array', '                            pushEvent(event, false);', 'Source-backed FogControl.update() field static_events.'),
        'just_loaded': a('bool', '                justLoaded = false;', 'Source-backed FogControl.update() field just_loaded.'),
        'throws': a('bool', '            int i = lastEntityUpdateIndex % size;', 'Source-backed FogControl.update() field throws.')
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
    entries = [('N2839', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2839', {})
    source_symbols.upsert_source_slice(GODOT, 'N2839', dict(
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

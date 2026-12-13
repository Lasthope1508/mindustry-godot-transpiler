"""FogControl.stop() register (N2740, bundled).

FogControl.stop() (core/src/mindustry/game/FogControl.java) is one of the six bundled methods of N2740
(batch C8-52 slice 5/5, research C8-36 SLOT-B5, Tier B, CANONICAL-ONLY).
Frame: thread-present flags + event-queue descriptors; interrupt descriptor list in Java order (static queue/thread before dynamic).

NOT a twin-register: java_method `FogControl.stop()` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line and as a substring, so the decl+body pair is clean. The
registry has 0 `source_fog_control_stop_state` symbols before this slice.

Bundled-slice note: this script registers ONLY FogControl.stop(). The other
methods of N2740 have their own register scripts and merge into the SAME
N2740 ledger entry (combined java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N1999 precedent); the merge is idempotent and
order preserving, so the scripts run in draft order. CANONICAL-ONLY: no
java_source is under /type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/FogControl.java'
JAVA_CLASS = 'mindustry.game.FogControl'
PROOF = '/root/C08FogControlStopProof'
OWNER = 'SourceGameState.source_fog_control_stop_state'
PREFIX = 'source_fog_control_stop_state'
TESTS = ['test_c08_fog_control_stop_registration', 'test_all_c08_fog_control_stop_input_evidence_is_exact', 'test_fog_control_stop_state', 'test_reference_graph_and_actual_c08_fog_control_stop']
SLICE_SOURCES = ['core/src/mindustry/game/FogControl.java']
EXACT_EXPRS = ['public final class FogControl implements CustomChunk{', '    void stop(){', '        lastEntityUpdateIndex = 0;', '        fog = null;', '        staticEvents.clear();', '        if(staticFogThread != null){', '            staticFogThread.interrupt();', '            staticFogThread = null;', '        dynamicEvents.clear();', '        if(dynamicFogThread != null){', '            dynamicFogThread.interrupt();', '            dynamicFogThread = null;']
JAVA_METHOD = 'FogControl.stop()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['FogControl.stop() Windows Godot proof -- debt in GOAL.md section 5: the N2740 proof runs headless on Linux here and waits for a Windows Godot run.', 'FogControl.stop() is CLEAN, verified at HEAD 14f380dc: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line and as a substring, so the decl+body pair is clean. Registry stem source_fog_control_stop_state 0-hit before this slice. No twin-register needed.', 'Frame: thread-present flags + event-queue descriptors; interrupt descriptor list in Java order (static queue/thread before dynamic). (research C8-36 SLOT-B5 descriptor-frame).', 'The other methods of the N2740 bundle (FogControl.stop(), FogControl.pushEvent(long, boolean), FogControl.forceUpdate(Team, Building), MapMarkers.write(DataOutput), MapMarkers.read(DataInput), MapMarkers.iterator()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY FogControl.stop().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2740.', 'The fog = null line is shared with the already-ported resetFog body; generic shared line, decl+body pair decides -- not a twin.', 'FogControl.stop() is package-private in Java; ported as a value-frame descriptor.']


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


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'static_thread_present': a('bool', '        if(staticFogThread != null){', 'Whether staticFogThread != null.'),
        'dynamic_thread_present': a('bool', '        if(dynamicFogThread != null){', 'Whether dynamicFogThread != null.'),
        'static_events': a('Array', '        staticEvents.clear();', 'Queued static fog events before stop.'),
        'dynamic_events': a('Array', '        dynamicEvents.clear();', 'Queued dynamic fog events before stop.'),
        'last_entity_update_index': a('int', '        lastEntityUpdateIndex = 0;', 'Entity update cursor before stop.'),
        'fog_present': a('bool', '        fog = null;', 'Whether fog != null before stop.'),
    }
    method_outputs = {
        'last_entity_update_index': a('int', '        lastEntityUpdateIndex = 0;', 'Cursor reset to 0.'),
        'fog': a('Variant', '        fog = null;', 'Fog array nulled.'),
        'fog_present': a('bool', '        fog = null;', 'Fog presence after stop.'),
        'static_events': a('Array', '        staticEvents.clear();', 'Static queue cleared.'),
        'dynamic_events': a('Array', '        dynamicEvents.clear();', 'Dynamic queue cleared.'),
        'static_thread_present': a('bool', '            staticFogThread = null;', 'Static thread reference nulled.'),
        'dynamic_thread_present': a('bool', '            dynamicFogThread = null;', 'Dynamic thread reference nulled.'),
        'interrupted': a('Array', '            staticFogThread.interrupt();', 'Thread names interrupted, Java order static then dynamic.'),
        'ops': a('Array', '    void stop(){', 'Ordered operation descriptors in Java order.'),
    }
    return method_inputs, method_outputs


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
    entries = [
        ('N2740', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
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
    existing = ledger.get('N2740', {})
    source_symbols.upsert_source_slice(GODOT, 'N2740', dict(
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

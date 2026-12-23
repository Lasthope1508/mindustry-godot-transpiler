"""Net.handleClientReceived(Packet) register (N2898, C8-46 SLOT-C1, canonical-only).

Event descriptor frame: allow gate, handled first, StreamBegin registers builder and sets current stream, StreamChunk without begin throws after handled, finished non-incremental stream recurses then clears current stream, incremental finish keeps it; priority gate dispatches, queues normal, drops low. StreamBuilder/Streamable callee bodies not ported, descriptor ops only.
FREE-check at HEAD 4a8ff112: ledger 2361 / registry 23727 before slice, N2898 free, planned files absent, GD symbol source_net_handle_client_received_state 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Net.java'
PROOF = '/root/C08NetHandleClientReceivedProof'
OWNER = 'SourceNetState.source_net_handle_client_received_state'
PREFIX = 'source_net_handle_client_received_state'
TESTS = ['test_c08_net_handle_client_received_registration', 'test_all_c08_net_handle_client_received_input_evidence_is_exact', 'test_handle_client_received_state', 'test_reference_graph_and_actual_c08_net_handle_client_received']
SLICE_SOURCES = ['core/src/mindustry/net/Net.java']
EXACT_EXPRS = ['    public void handleClientReceived(Packet object){', '        if(!object.allow(false)){', '        object.handled();', '        if(object instanceof StreamBegin b){', '            streams.put(b.id, currentStream = new StreamBuilder(b, ((Streamable)Net.newPacket(b.type)).incremental()));', '            b.incrementalStream = currentStream.incrementalStream;', '            var listeners = clientListeners.get(StreamBegin.class);', '            if(listeners != null) listeners.get(object);', '        }else if(object instanceof StreamChunk c){', '            StreamBuilder builder = streams.get(c.id);', '            if(builder == null){', '                throw new RuntimeException("Received stream chunk without a StreamBegin beforehand!");', '            builder.add(c.data);', '            if(ui.loadfrag.showingProgress()){', '                ui.loadfrag.setProgress(builder.progress());', '                ui.loadfrag.snapProgress();', '            netClient.resetTimeout();', '            if(builder.isDone()){', '                streams.remove(builder.id);', '                if(!builder.incremental){', '                    handleClientReceived(builder.build());', '                    currentStream = null;', '                    builder.incrementalStream.finish();', '            int p = object.getPriority();', '            if(clientLoaded || p == Packet.priorityHigh){', '                if(clientListeners.get(object.getClass()) != null){', '                    clientListeners.get(object.getClass()).get(object);', '                    object.handleClient();', '            }else if(p != Packet.priorityLow){', '                packetQueue.add(object);']
JAVA_METHOD = 'Net.handleClientReceived(Packet)'
JAVA_CLASS = 'mindustry.net.Net'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Net.handleClientReceived(Packet) Windows Godot proof -- debt in GOAL.md section 5: the N2898 proof runs headless on Linux here and waits for a Windows Godot run.', 'Event descriptor frame: StreamBuilder/Streamable callee bodies not ported (batch later), descriptor ops only; loadfrag and resetTimeout are callee-result ops; priorityHigh=2, priorityLow=0.', 'FREE-check at HEAD 4a8ff112: java_method exact/prefix 0-hit, body literals checked in exact_exprs (owned generic brace/return/else lines not re-claimed), registry stem and GD symbol 0-hit, planned files absent, N2898 free, ledger 2361 / registry 23727 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'packet': a('Dictionary', '        if(!object.allow(false)){', 'Packet descriptor: allow/kind/id/type/incremental/data/priority/packet_class callee results.'),
        'client_loaded': a('bool', '            if(clientLoaded || p == Packet.priorityHigh){', 'Client loaded flag for the priority gate.'),
        'streams': a('Dictionary', '            StreamBuilder builder = streams.get(c.id);', 'Stream builder descriptors by id; callee body not ported.'),
        'client_listeners': a('Dictionary', '            var listeners = clientListeners.get(StreamBegin.class);', 'Listener presence by packet class token.'),
        'packet_queue': a('Array', '                packetQueue.add(object);', 'Queued packet descriptors.'),
        'current_stream': a('Variant', '            streams.put(b.id, currentStream = new StreamBuilder(b, ((Streamable)Net.newPacket(b.type)).incremental()));', 'Current stream builder descriptor or null.'),
        'loadfrag_showing': a('bool', '            if(ui.loadfrag.showingProgress()){', 'Load fragment progress visibility callee result.')
    }
    method_outputs = {
        'ops': a('Array', '        object.handled();', 'Dispatch ops in Java order.'),
        'streams': a('Dictionary', '                streams.remove(builder.id);', 'Stream builders after the call.'),
        'current_stream': a('Variant', '                    currentStream = null;', 'Current stream after the call; incremental finish keeps it.'),
        'packet_queue': a('Array', '                packetQueue.add(object);', 'Queue after the call.'),
        'thrown': a('String', '                throw new RuntimeException("Received stream chunk without a StreamBegin beforehand!");', 'Thrown descriptor or empty.')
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
    entries = [
        ('N2898', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2898', {})
    source_symbols.upsert_source_slice(GODOT, 'N2898', dict(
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

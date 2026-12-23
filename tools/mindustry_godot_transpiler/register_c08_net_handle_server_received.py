"""Net.handleServerReceived(NetConnection,Packet) register (N2898, C8-46 SLOT-C1, canonical-only).

Event descriptor frame: allow gate, unconnected normal-priority packets drop before handled, high priority bypasses, listener or handleServer dispatch; ValidateException direct or wrapped as cause is swallowed with debug, other RuntimeException rethrows.
FREE-check at HEAD 4a8ff112: ledger 2361 / registry 23727 before slice, N2898 free, planned files absent, GD symbol source_net_handle_server_received_state 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Net.java'
PROOF = '/root/C08NetHandleServerReceivedProof'
OWNER = 'SourceNetState.source_net_handle_server_received_state'
PREFIX = 'source_net_handle_server_received_state'
TESTS = ['test_c08_net_handle_server_received_registration', 'test_all_c08_net_handle_server_received_input_evidence_is_exact', 'test_handle_server_received_state', 'test_reference_graph_and_actual_c08_net_handle_server_received']
SLICE_SOURCES = ['core/src/mindustry/net/Net.java']
EXACT_EXPRS = ['    public void handleServerReceived(NetConnection connection, Packet object){', '        if(!object.allow(true)){', '            if(connection.hasConnected || object.getPriority() == Packet.priorityHigh){', '                object.handled();', '                if(serverListeners.get(object.getClass()) != null){', '                    serverListeners.get(object.getClass()).get(connection, object);', '                    object.handleServer(connection);', '        }catch(ValidateException e){', '            debug("Validation failed for \'@\': @", e.player, e.getMessage());', '        }catch(RuntimeException e){', '            if(e.getCause() instanceof ValidateException v){', '                debug("Validation failed for \'@\': @", v.player, v.getMessage());', '                throw e;']
JAVA_METHOD = 'Net.handleServerReceived(NetConnection,Packet)'
JAVA_CLASS = 'mindustry.net.Net'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Net.handleServerReceived(NetConnection,Packet) Windows Godot proof -- debt in GOAL.md section 5: the N2898 proof runs headless on Linux here and waits for a Windows Godot run.', 'Event descriptor frame: ValidateException swallowed direct or wrapped; packet error descriptor models the dispatch throw; handled runs before the throw.', 'FREE-check at HEAD 4a8ff112: java_method exact/prefix 0-hit, body literals checked in exact_exprs (owned generic brace/return/else lines not re-claimed), registry stem and GD symbol 0-hit, planned files absent, N2898 free, ledger 2361 / registry 23727 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'connection': a('Dictionary', '            if(connection.hasConnected || object.getPriority() == Packet.priorityHigh){', 'Connection descriptor with has_connected flag.'),
        'packet': a('Dictionary', '        if(!object.allow(true)){', 'Packet descriptor: allow/priority/packet_class/error callee results.'),
        'server_listeners': a('Dictionary', '                if(serverListeners.get(object.getClass()) != null){', 'Listener presence by packet class token.')
    }
    method_outputs = {
        'ops': a('Array', '                object.handled();', 'Dispatch or debug ops in Java order.'),
        'thrown': a('String', '                throw e;', 'Rethrown runtime descriptor or empty.')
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

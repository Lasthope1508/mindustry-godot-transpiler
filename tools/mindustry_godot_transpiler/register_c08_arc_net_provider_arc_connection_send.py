"""
ArcNetProvider.ArcConnection.send(Object,boolean) register (N2900, C8-46 SLOT-C3, canonical-only).

Descriptor frame: disconnected is a silent no-op; reliable sends TCP, unreliable UDP; any exception is caught, logged, the connection closes with DcReason.error, and the arbitrary data is removed from connections only when it is an ArcConnection. Owned generic else/catch lines are not re-claimed.
FREE-check at HEAD ff84a02b: java_method exact/prefix 0-hit (bare sendStream/send only other classes N2694/N2897), body literals 0-hit in exact_exprs except owned generic lines not re-claimed, registry stem and GD symbol 0-hit, planned files absent, N2900 free, ledger 2363 / registry 23768 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127. GD home SourceNetState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/ArcNetProvider.java'
PROOF = '/root/C08ArcNetProviderArcConnectionSendProof'
OWNER = 'SourceNetState.source_arc_net_provider_arc_connection_send_state'
PREFIX = 'source_arc_net_provider_arc_connection_send_state'
TESTS = ['test_c08_arc_net_provider_arc_connection_send_registration', 'test_all_c08_arc_net_provider_arc_connection_send_input_evidence_is_exact', 'test_arc_net_provider_arc_connection_send_state', 'test_reference_graph_and_actual_c08_arc_net_provider_arc_connection_send']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['        public void send(Object object, boolean reliable){', '                if(connection.isConnected()){', '                    if(reliable){', '                        connection.sendTCP(object);', '                        connection.sendUDP(object);', '                Log.err(e);', '                Log.info("Error sending packet. Disconnecting invalid client!");', '                connection.close(DcReason.error);', '                if(connection.getArbitraryData() instanceof ArcConnection k){', '                    connections.remove(k);']
JAVA_METHOD = 'ArcNetProvider.ArcConnection.send(Object,boolean)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider.ArcConnection'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.ArcConnection.send(Object,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2900 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: DcReason.error close and Log calls are descriptor ops; removal from connections happens only when getArbitraryData() is an ArcConnection, and a disconnected send never reaches the catch leg.', 'FREE-check at HEAD ff84a02b: java_method exact/prefix 0-hit (bare sendStream/send only other classes N2694/N2897), body literals 0-hit in exact_exprs except owned generic lines not re-claimed, registry stem and GD symbol 0-hit, planned files absent, N2900 free, ledger 2363 / registry 23768 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127. Owned generic lines not re-claimed: the else and catch(Exception) lines already owned by earlier slices.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'object': a('Variant', '        public void send(Object object, boolean reliable){', 'Packet object descriptor.'),
        'reliable': a('bool', '                    if(reliable){', 'Reliable flag selecting TCP over UDP.'),
        'connected': a('bool', '                if(connection.isConnected()){', 'connection.isConnected() result.'),
        'send_error': a('String', '                Log.err(e);', 'Exception descriptor from the send leg, empty when none.'),
        'arbitrary_data': a('Variant', '                if(connection.getArbitraryData() instanceof ArcConnection k){', 'connection.getArbitraryData() result.'),
        'arbitrary_is_arc_connection': a('bool', '                if(connection.getArbitraryData() instanceof ArcConnection k){', 'Whether arbitrary data is an ArcConnection.'),
        'connections': a('Array', '                    connections.remove(k);', 'Provider connections list descriptor.'),
    }
    method_outputs = {
        'ops': a('Array', '                        connection.sendTCP(object);', 'Send, log, close and remove ops in Java order.'),
        'sent': a('bool', '                        connection.sendTCP(object);', 'Whether the packet was sent without error.'),
        'closed': a('bool', '                connection.close(DcReason.error);', 'Whether the error leg closed the connection.'),
        'remaining_connections': a('Array', '                    connections.remove(k);', 'Connections after any removal.'),
        'error': a('Variant', '                Log.err(e);', 'Caught exception descriptor or null.'),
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
        ('N2900', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2900', {})
    source_symbols.upsert_source_slice(GODOT, 'N2900', dict(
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

"""ArcNetProvider.connectClient(String,int,Runnable) register (N2904, C8-47 SLOT-C2, canonical-only).

Descriptor frame: UDP error-rate reset runs synchronously before the daemon spawn; inside, client.stop() precedes the named "Net Client" run thread, connect timeout 5000 with the same port on both legs, success only after connect; outer exception handled only while isConnecting, run leg swallows ClosedSelectorException and handles any other error.
FREE-check at HEAD c4b8db6f: ledger 2367 / registry 23890 before slice, N2904 free, planned files absent, GD symbol source_arc_net_provider_connect_client_state 0-hit, java_method exact/prefix 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState. Draft lines 210-235 off by one; upstream decl is 211-235.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/ArcNetProvider.java'
PROOF = '/root/C08ArcNetProviderConnectClientProof'
OWNER = 'SourceNetState.source_arc_net_provider_connect_client_state'
PREFIX = 'source_arc_net_provider_connect_client_state'
TESTS = ['test_c08_arc_net_provider_connect_client_registration', 'test_all_c08_arc_net_provider_connect_client_input_evidence_is_exact', 'test_arc_net_provider_connect_client_state', 'test_reference_graph_and_actual_c08_arc_net_provider_connect_client']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['    public void connectClient(String ip, int port, Runnable success){', '        Threads.daemon(() -> {', '                client.stop();', '                Threads.daemon("Net Client", () -> {', '                        client.run();', '                        if(!(e instanceof ClosedSelectorException)) net.handleException(e);', '                client.connect(5000, ip, port, port);', '                success.run();', '                if(netClient.isConnecting()){', '                    net.handleException(e);']
JAVA_METHOD = 'ArcNetProvider.connectClient(String,int,Runnable)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.connectClient(String,int,Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2904 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: Threads.daemon/client/netClient are callee-result descriptors, bodies not ported here; run leg outcome modeled separately because it is concurrent, and a stop failure means the ClosedSelectorException run leg never spawns. clientUdpErrorRate.reset() line already owned by N2893, not re-claimed; generic try/catch/brace lines not re-claimed.', 'FREE-check at HEAD c4b8db6f: java_method exact/prefix 0-hit, body literals checked in exact_exprs (reset line owned N2893, generic try/catch owned), registry stem and GD symbol 0-hit, planned files absent, N2904 free, ledger 2367 / registry 23890 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'ip': a('String', '    public void connectClient(String ip, int port, Runnable success){', 'Target ip.'),
        'port': a('int', '                client.connect(5000, ip, port, port);', 'Target port used for both TCP and UDP legs.'),
        'success': a('Variant', '                success.run();', 'Success callback token, run only after connect returns.'),
        'throw_at': a('String', '                client.stop();', 'Outer try failure stage descriptor: stop, connect, success, or empty.'),
        'error': a('Variant', '                    net.handleException(e);', 'Outer exception descriptor or null.'),
        'is_connecting': a('bool', '                if(netClient.isConnecting()){', 'netClient.isConnecting() callee result gating handleException.'),
        'run_error': a('String', '                        if(!(e instanceof ClosedSelectorException)) net.handleException(e);', 'Run leg exception descriptor; ClosedSelectorException is swallowed.')
    }
    method_outputs = {
        'ops': a('Array', '        Threads.daemon(() -> {', 'Reset, daemon, stop, run-thread spawn, connect, success and handling in Java order.'),
        'run_ops': a('Array', '                        client.run();', 'Concurrent run leg ops; empty when stop fails before spawn.'),
        'success_ran': a('bool', '                success.run();', 'Whether the success callback was reached.'),
        'handled': a('bool', '                if(netClient.isConnecting()){', 'Whether the outer exception went to handleException.'),
        'run_handled': a('bool', '                        if(!(e instanceof ClosedSelectorException)) net.handleException(e);', 'Whether the run leg exception went to handleException.'),
        'error': a('Variant', '                    net.handleException(e);', 'Outer exception descriptor or null; never propagates.')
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
        ('N2904', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2904', {})
    source_symbols.upsert_source_slice(GODOT, 'N2904', dict(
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

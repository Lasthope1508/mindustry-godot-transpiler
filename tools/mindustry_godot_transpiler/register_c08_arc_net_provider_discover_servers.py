"""ArcNetProvider.discoverServers(Cons<Host>,Runnable) register (N2904, C8-47 SLOT-C2, canonical-only).

Descriptor frame: discoverHosts 3000ms multicast; per packet dedupe by equal address or both-local, readServerData callee result (ported N2903) with elapsed ping, callback posted before the address is recorded, failures printStackTrace and are not remembered so the same host retries; done posted at the end. Distinct from Net.discoverServers delegate (N2887, different class).
FREE-check at HEAD c4b8db6f: ledger 2367 / registry 23890 before slice, N2904 free, planned files absent, GD symbol source_arc_net_provider_discover_servers_state 0-hit, java_method exact/prefix 0-hit (Net.discoverServers N2887 is a different class). Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState. Draft lines 294-315 off by one; upstream decl is 295-315.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/ArcNetProvider.java'
PROOF = '/root/C08ArcNetProviderDiscoverServersProof'
OWNER = 'SourceNetState.source_arc_net_provider_discover_servers_state'
PREFIX = 'source_arc_net_provider_discover_servers_state'
TESTS = ['test_c08_arc_net_provider_discover_servers_registration', 'test_all_c08_arc_net_provider_discover_servers_input_evidence_is_exact', 'test_arc_net_provider_discover_servers_state', 'test_reference_graph_and_actual_c08_arc_net_provider_discover_servers']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['    public void discoverServers(Cons<Host> callback, Runnable done){', '        Seq<InetAddress> foundAddresses = new Seq<>();', '        client.discoverHosts(port, multicastGroup, multicastPort, 3000, packet -> {', '            synchronized(foundAddresses){', '                    if(foundAddresses.contains(address -> address.equals(packet.getAddress()) || (isLocal(address) && isLocal(packet.getAddress())))){', '                    Core.app.post(() -> callback.get(host));', '                    foundAddresses.add(packet.getAddress());', '        }, () -> Core.app.post(done));']
JAVA_METHOD = 'ArcNetProvider.discoverServers(Cons<Host>,Runnable)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.discoverServers(Cons<Host>,Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2904 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: client.discoverHosts/isLocal/Core.app.post are callee-result descriptors; NetworkIO.readServerData body ported at N2903, and its ByteBuffer.wrap plus readServerData lines plus long time = Time.millis(); are already owned by N2899, not re-claimed; e.printStackTrace(); generic line owned by N2774/N2839, generic try/catch/return lines not re-claimed. Callback post precedes foundAddresses.add, so a post failure also leaves the address unrecorded.', 'FREE-check at HEAD c4b8db6f: java_method exact/prefix 0-hit (Net.discoverServers N2887 different class), body literals checked in exact_exprs (owned lines above not re-claimed), registry stem and GD symbol 0-hit, planned files absent, N2904 free, ledger 2367 / registry 23890 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'callback': a('Variant', '                    Core.app.post(() -> callback.get(host));', 'Host callback token, posted before the address is recorded.'),
        'done': a('Variant', '        }, () -> Core.app.post(done));', 'Done callback token, posted when discovery ends.'),
        'port': a('int', '        client.discoverHosts(port, multicastGroup, multicastPort, 3000, packet -> {', 'Discovery port (Vars.port supplied by frame).'),
        'multicast_group': a('String', '        client.discoverHosts(port, multicastGroup, multicastPort, 3000, packet -> {', 'Multicast group descriptor.'),
        'multicast_port': a('int', '        client.discoverHosts(port, multicastGroup, multicastPort, 3000, packet -> {', 'Multicast port descriptor.'),
        'start_millis': a('int', '        Seq<InetAddress> foundAddresses = new Seq<>();', 'Time.millis() start descriptor; elapsed ping is now minus start.'),
        'packets': a('Array', '                    if(foundAddresses.contains(address -> address.equals(packet.getAddress()) || (isLocal(address) && isLocal(packet.getAddress())))){', 'Packet descriptors: address, is_local, now_millis, data, read_result, post_error.')
    }
    method_outputs = {
        'ops': a('Array', '        client.discoverHosts(port, multicastGroup, multicastPort, 3000, packet -> {', 'Discovery, per-packet dedupe/read/post/add or print, and done post in Java order.'),
        'found_addresses': a('Array', '                    foundAddresses.add(packet.getAddress());', 'Recorded addresses in add order; failures are not recorded.'),
        'posted_hosts': a('Array', '                    Core.app.post(() -> callback.get(host));', 'Hosts whose callback post succeeded.'),
        'deduped_count': a('int', '                    if(foundAddresses.contains(address -> address.equals(packet.getAddress()) || (isLocal(address) && isLocal(packet.getAddress())))){', 'Packets skipped by equal-address or both-local dedupe.'),
        'error_count': a('int', '            synchronized(foundAddresses){', 'Packets whose parse or post failure printed a stack trace.')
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

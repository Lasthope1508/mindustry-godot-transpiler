"""ArcNetProvider.pingHost(String,int,Cons<Host>,Cons<Exception>) register (N2899, C8-46 SLOT-C2, canonical-only).

Descriptor frame: direct pingHostImpl callee-result posts valid; IOException falls back to SRV records only at Vars.port, record failures swallowed, first success returns; otherwise invalid receives the original exception. Distinct from Net.pingHost delegate (N2887, different class).
FREE-check at HEAD ade7eae9: ledger 2362 / registry 23744 before slice, N2899 free, planned files absent, GD symbol source_arc_net_provider_ping_host_state 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/ArcNetProvider.java'
PROOF = '/root/C08ArcNetProviderPingHostProof'
OWNER = 'SourceNetState.source_arc_net_provider_ping_host_state'
PREFIX = 'source_arc_net_provider_ping_host_state'
TESTS = ['test_c08_arc_net_provider_ping_host_registration', 'test_all_c08_arc_net_provider_ping_host_input_evidence_is_exact', 'test_arc_net_provider_ping_host_state', 'test_reference_graph_and_actual_c08_arc_net_provider_ping_host']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['    public void pingHost(String address, int port, Cons<Host> valid, Cons<Exception> invalid){', '            var host = pingHostImpl(address, port);', '            Core.app.post(() -> valid.get(host));', '            if(port == Vars.port){', '                for(var record : ArcDns.getSrvRecords("_mindustry._tcp." + address)){', '                        var host = pingHostImpl(record.target, record.port);', '            Core.app.post(() -> invalid.get(e));']
JAVA_METHOD = 'ArcNetProvider.pingHost(String,int,Cons<Host>,Cons<Exception>)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.pingHost(String,int,Cons<Host>,Cons<Exception>) Windows Godot proof -- debt in GOAL.md section 5: the N2899 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: SRV fallback only when port == Vars.port; pingHostImpl and ArcDns.getSrvRecords are callee-result descriptors, bodies not ported here; second Core.app.post valid line inside the SRV loop is the same literal claimed once in exact_exprs.', 'FREE-check at HEAD ade7eae9: java_method exact/prefix 0-hit (Net.pingHost N2887 is a different class), body literals checked in exact_exprs (owned generic catch/return lines not re-claimed), registry stem and GD symbol 0-hit, planned files absent, N2899 free, ledger 2362 / registry 23744 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'address': a('String', '    public void pingHost(String address, int port, Cons<Host> valid, Cons<Exception> invalid){', 'Target address.'),
        'port': a('int', '            if(port == Vars.port){', 'Target port; SRV fallback gate compares it to Vars.port.'),
        'vars_port': a('int', '            if(port == Vars.port){', 'Vars.port default (6567) supplied by frame.'),
        'direct': a('Dictionary', '            var host = pingHostImpl(address, port);', 'Direct impl callee result: host or IOException error.'),
        'srv_records': a('Array', '                for(var record : ArcDns.getSrvRecords("_mindustry._tcp." + address)){', 'SRV records with target/port/result callee descriptors.'),
        'valid': a('Variant', '            Core.app.post(() -> valid.get(host));', 'Valid callback token.'),
        'invalid': a('Variant', '            Core.app.post(() -> invalid.get(e));', 'Invalid callback token.')
    }
    method_outputs = {
        'ops': a('Array', '                        var host = pingHostImpl(record.target, record.port);', 'Impl attempts, SRV query and posts in Java order.'),
        'posted': a('String', '            Core.app.post(() -> valid.get(host));', 'Which callback was posted: valid or invalid.'),
        'host': a('Variant', '            var host = pingHostImpl(address, port);', 'Posted host or null.'),
        'error': a('Variant', '            Core.app.post(() -> invalid.get(e));', 'Original IOException descriptor or null.')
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
        ('N2899', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2899', {})
    source_symbols.upsert_source_slice(GODOT, 'N2899', dict(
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

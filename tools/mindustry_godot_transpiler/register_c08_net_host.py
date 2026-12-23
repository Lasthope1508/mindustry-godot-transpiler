"""Net.host(int) register (N2892, C8-45 SLOT-B1, canonical-only).

Delegate descriptor frame: provider.hostServer(port) runs first; if it throws IOException, active/server are never set and the 60f platform RPC task is never scheduled (null fields mark the untouched prior state). On success both fields are true and the delayed updateRPC op is last. Port passes through unvalidated.
FREE-check at HEAD 386bdf19: ledger 2355 / registry 23600 before slice, N2892 free, planned files absent, GD symbol source_net_host_state 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Net.java'
PROOF = '/root/C08NetHostProof'
OWNER = 'SourceNetState.source_net_host_state'
PREFIX = 'source_net_host_state'
TESTS = ['test_c08_net_host_registration', 'test_all_c08_net_host_input_evidence_is_exact', 'test_net_host_state', 'test_reference_graph_and_actual_c08_net_host']
SLICE_SOURCES = ['core/src/mindustry/net/Net.java']
EXACT_EXPRS = ['    public void host(int port) throws IOException{', '        provider.hostServer(port);', '        server = true;', '        Time.runTask(60f, platform::updateRPC);']
JAVA_METHOD = 'Net.host(int)'
JAVA_CLASS = 'mindustry.net.Net'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Net.host(int) Windows Godot proof -- debt in GOAL.md section 5: the N2892 proof runs headless on Linux here and waits for a Windows Godot run.', 'Delegate descriptor: provider.hostServer body and platform.updateRPC are callee-result ops. The active = true; line is already exact-owned by N2684 and not re-claimed.', 'FREE-check at HEAD 386bdf19: java_method Net.host(int) 0-hit exact/prefix (bare-name hits are other classes), body literals checked in exact_exprs, registry stem and GD symbol source_net_host_state 0-hit, planned files absent, N2892 free, ledger 2355 / registry 23600 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'port': a('int', '    public void host(int port) throws IOException{', 'Server port, passed to the provider unvalidated.'),
        'provider_throws': a('bool', '        provider.hostServer(port);', 'Whether provider.hostServer throws IOException.'),
    }
    method_outputs = {
        'ops': a('Array', '        provider.hostServer(port);', 'Provider host op first, delayed RPC task op last on success.'),
        'active': a('Variant', '        server = true;', 'True on success; null when the provider leg threw before assignment.'),
        'server': a('Variant', '        server = true;', 'True on success; null when the provider leg threw before assignment.'),
        'error': a('Variant', '    public void host(int port) throws IOException{', 'io_exception on the throw leg, null on success.'),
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
        ('N2892', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2892', {})
    source_symbols.upsert_source_slice(GODOT, 'N2892', dict(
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

"""
Streamable.StreamBuilder.build() register (N2902, C8-47 SLOT-B1, canonical-only).

StreamBuilder.build: Net.newPacket(type) with buffer bytes attached as stream; no isDone check, buffer not cleared.
FREE-check at HEAD 6fd97e60: java_method exact/prefix 0-hit for all six methods, characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (try{/}else{/return; and the shared close declaration owned by N2893; queue.clear generic owned, deferred), registry stem boundary and GD symbol 0-hit, planned files absent, N2902 free, ledger 2365 / registry 23812 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Streamable.java'
PROOF = '/root/C08StreamableStreamBuilderBuildProof'
OWNER = 'SourceNetState.source_streamable_stream_builder_build_state'
PREFIX = 'source_streamable_stream_builder_build_state'
TESTS = ['test_c08_streamable_stream_builder_build_registration', 'test_all_c08_streamable_stream_builder_build_input_evidence_is_exact', 'test_streamable_stream_builder_build_state', 'test_reference_graph_and_actual_c08_streamable_stream_builder_build']
SLICE_SOURCES = ['core/src/mindustry/net/Streamable.java']
EXACT_EXPRS = ['        public Streamable build(){', '            Streamable s = Net.newPacket(type);', '            s.stream = new ByteArrayInputStream(stream.toByteArray());', '            return s;']
JAVA_METHOD = 'Streamable.StreamBuilder.build()'
JAVA_CLASS = 'mindustry.net.Streamable.StreamBuilder'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Streamable.StreamBuilder.build() Windows Godot proof -- debt in GOAL.md section 5: the N2902 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: Net.newPacket(type) is callee-result only; build does not check isDone and does not clear the buffer, so a second build yields an independent packet.', 'FREE-check at HEAD 6fd97e60: java_method exact/prefix 0-hit for all six methods, characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (try{/}else{/return; and the shared close declaration owned by N2893; queue.clear generic owned, deferred), registry stem boundary and GD symbol 0-hit, planned files absent, N2902 free, ledger 2365 / registry 23812 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'type': a('int', '            Streamable s = Net.newPacket(type);', 'StreamBegin type byte selecting the packet class.'),
        'stream_bytes': a('PackedByteArray', '            s.stream = new ByteArrayInputStream(stream.toByteArray());', 'Buffer bytes at build time.'),
        'new_packet': a('Variant', '            Streamable s = Net.newPacket(type);', 'Net.newPacket(type) callee-result token.'),
        'received': a('int', '            return s;', 'received field, untouched by build (no isDone check).'),
        'total': a('int', '            return s;', 'total field, untouched by build.'),
    }
    method_outputs = {
        'ops': a('Array', '            Streamable s = Net.newPacket(type);', 'newPacket then attach-stream ops.'),
        'packet': a('Variant', '            return s;', 'Built Streamable token.'),
        'stream': a('PackedByteArray', '            s.stream = new ByteArrayInputStream(stream.toByteArray());', 'Bytes attached as the packet stream.'),
        'buffer': a('PackedByteArray', '            s.stream = new ByteArrayInputStream(stream.toByteArray());', 'Builder buffer after build, not cleared.'),
        'received': a('int', '            return s;', 'received unchanged.'),
        'total': a('int', '            return s;', 'total unchanged.'),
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
        ('N2902', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2902', {})
    source_symbols.upsert_source_slice(GODOT, 'N2902', dict(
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

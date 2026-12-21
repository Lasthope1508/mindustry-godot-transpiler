"""JsonIO.copy(T) register (N2861, bundled).

JsonIO.copy(T) is one of the eleven methods of N2861 (research C8-42 SLOT-A1, Tier A, canonical-only -- io/ has no /type/ segment, no mirror contract).
Frame F2 JsonIO-string approved by Lasthope 2026-12-21: GD recreates delegate semantics and JSON text handling; arc Json callee results arrive as descriptors. TWIN-REGISTER approved by Lasthope 2026-12-21: decl + body lines are already exact_exprs of original owner N2505 (Rules.copy callee evidence) and are NOT re-claimed here; EXACT_EXPRS is empty for this method.
FREE-check at HEAD f126ed5c: java_method prefix JsonIO./CustomJson. 0-hit for all eleven A1 methods, body literals free except JsonIO.copy(T) owned by N2505 (twin approved), registry stems and GD symbols 0-hit, planned files absent, N2861 free. No shorthand-ported GD function exists.
Bundled-slice note: the eleven N2861 methods (JsonIO.writeBytes(Object,Class<?>,DataOutputStream); JsonIO.readBytes(Class<T>,Class<?>,DataInputStream); JsonIO.write(Object); JsonIO.copy(T,T); JsonIO.copy(T); JsonIO.read(Class<T>,String); JsonIO.read(Class<T>,T,String); JsonIO.print(String); JsonIO.classTag(String,Class<?>); JsonIO.CustomJson.fromJson(Class<T>,String); JsonIO.CustomJson.fromBaseJson(Class<T>,T,String)) have their own register scripts merging into the SAME N2861 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. GD home SourceJsonIOState (new file), Java order.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/JsonIO.java'
PROOF = '/root/C08JsonIOCopyProof'
OWNER = 'SourceJsonIOState.source_json_io_copy_state'
TESTS = ['test_c08_json_io_copy_registration', 'test_all_c08_json_io_copy_input_evidence_is_exact', 'test_json_io_copy_state', 'test_reference_graph_and_actual_c08_json_io_copy']
SLICE_SOURCES = ['core/src/mindustry/io/JsonIO.java']
EXACT_EXPRS = []
JAVA_METHOD = 'JsonIO.copy(T)'
JAVA_CLASS = 'mindustry.io.JsonIO'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['JsonIO.copy(T) Windows Godot proof -- debt in GOAL.md section 5: the N2861 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21: JsonIO.copy(T) decl + return lines are exact_exprs of original owner N2505 and are NOT re-claimed in N2861; register docstring and deferred_exprs record twin-register + N2505 as original owner.', 'Frame F2 JsonIO-string approved by Lasthope 2026-12-21 (research C8-42 SLOT-A1): GD recreates delegate order, io.anuke. stripping, null-object/null-text NullPointerException legs, classTag dual registration and CustomJson base-object order; arc Json callee results are descriptors, serializer bodies belong to A2/A3/B1/B2/C1/C2 slots.', 'Bundled-slice note: eleven N2861 methods merge into one ledger entry; each method has its own register/test/proof. Canonical-only: no mirror contract.']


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
        'object': a('Variant', '        return read((Class<T>)object.getClass(), write(object));', 'Object descriptor; null throws at object.getClass(), evaluated before write(object).'),
        'object_class': a('String', '        return read((Class<T>)object.getClass(), write(object));', 'object.getClass() name passed to read.'),
        'json_text': a('String', '        return read((Class<T>)object.getClass(), write(object));', 'Precomputed write(object) JSON string fed into read (F2 callee result).'),
        'parsed': a('Variant', '        return read((Class<T>)object.getClass(), write(object));', 'Precomputed read result: the deep copy descriptor.'),
    }
    method_outputs = {
        'ops': a('Array', '        return read((Class<T>)object.getClass(), write(object));', 'write leg before read leg; read strips io.anuke. from the text.'),
        'result': a('Variant', '        return read((Class<T>)object.getClass(), write(object));', 'Deep copy descriptor, or null on the null-object throw.'),
        'error': a('String', '        return read((Class<T>)object.getClass(), write(object));', 'Empty, or NullPointerException for a null object.'),
        'completed': a('bool', '        return read((Class<T>)object.getClass(), write(object));', 'False only on the null-object throw.'),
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
        ('N2861', OWNER, 'source_json_io_copy_state', JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed JsonIO.copy(T) state from JsonIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed JsonIO.copy(T) state from JsonIO.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2861', {})
    source_symbols.upsert_source_slice(GODOT, 'N2861', dict(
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

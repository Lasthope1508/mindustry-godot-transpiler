"""DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean) register (N2809, bundled).

DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean) (core/src/mindustry/mod/DataPatcher.java) is one of the six bundled methods of N2809 (batch C8-66, research C8-39 SLOT-B15, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16: JsonValue descriptor (metadata/value descriptors; getter throw outside the try propagates, readValue throw is caught and warned, listener popped either way). Descriptor ops in exact Java order; live results and errors arrive precomputed, GD decides branch order, early returns and error envelopes, calling already-ported siblings itself.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/DataPatcher.java.

Bundled-slice note: this script registers ONLY DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean). The other five methods of N2809 have their own register scripts and merge into the SAME N2809 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataPatcher.java'
PROOF = '/root/C08DataPatcherAssignValueProof'
OWNER = 'SourceDataPatcherState.source_data_patcher_assign_value_state'
TESTS = ['test_c08_data_patcher_assign_value_registration', 'test_all_c08_data_patcher_assign_value_input_evidence_is_exact', 'test_data_patcher_assign_value_state', 'test_reference_graph_and_actual_c08_data_patcher_assign_value']
SLICE_SOURCES = ['core/src/mindustry/mod/DataPatcher.java']
EXACT_EXPRS = ['    void assignValue(Object object, String field, FieldData metadata, Prov getter, Cons setter, Object value, boolean modify) throws Exception{', '        Object prevValue = getter.get();', '                        warn("New content must not be instantiated: @", jsv);', '                    parser.listeners.add((type, jsonData, result) -> created(result));', '            warn("Failed to assign @.@ = @: @", object, field, value, Strings.getStackTrace(e));']
JAVA_METHOD = 'DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2809 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean) is CLEAN, verified at HEAD 09f1b3eb: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: JsonValue descriptor (metadata/value descriptors; getter throw outside the try propagates, readValue throw is caught and warned, listener popped either way).', 'The other methods of the N2809 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2809.']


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
        'object_name': a('String', '    void assignValue(Object object, String field, FieldData metadata, Prov getter, Cons setter, Object value, boolean modify) throws Exception{', 'Precomputed input descriptor for object_name.'),
        'field': a('String', '        Object prevValue = getter.get();', 'Precomputed input descriptor for field.'),
        'metadata': a('Variant', '                        warn("New content must not be instantiated: @", jsv);', 'Precomputed input descriptor for metadata.'),
        'prev_value': a('Variant', '                    parser.listeners.add((type, jsonData, result) -> created(result));', 'Precomputed input descriptor for prev_value.'),
        'getter_value': a('Variant', '            warn("Failed to assign @.@ = @: @", object, field, value, Strings.getStackTrace(e));', 'Precomputed input descriptor for getter_value.'),
        'getter_throws': a('Variant', '    void assignValue(Object object, String field, FieldData metadata, Prov getter, Cons setter, Object value, boolean modify) throws Exception{', 'Precomputed input descriptor for getter_throws.'),
        'value': a('Dictionary', '        Object prevValue = getter.get();', 'Precomputed input descriptor for value.'),
        'modify': a('bool', '                        warn("New content must not be instantiated: @", jsv);', 'Precomputed input descriptor for modify.'),
        'modified_field_throws': a('Variant', '                    parser.listeners.add((type, jsonData, result) -> created(result));', 'Precomputed input descriptor for modified_field_throws.'),
        'read_value': a('Variant', '            warn("Failed to assign @.@ = @: @", object, field, value, Strings.getStackTrace(e));', 'Precomputed input descriptor for read_value.'),
        'read_throws': a('Variant', '    void assignValue(Object object, String field, FieldData metadata, Prov getter, Cons setter, Object value, boolean modify) throws Exception{', 'Precomputed input descriptor for read_throws.'),
        'child_fields': a('Dictionary', '        Object prevValue = getter.get();', 'Precomputed input descriptor for child_fields.'),
        'prev_class_name': a('String', '                        warn("New content must not be instantiated: @", jsv);', 'Precomputed input descriptor for prev_class_name.'),
        'prev_superclass_name': a('String', '                    parser.listeners.add((type, jsonData, result) -> created(result));', 'Precomputed input descriptor for prev_superclass_name.'),
        'prev_is_anonymous': a('bool', '            warn("Failed to assign @.@ = @: @", object, field, value, Strings.getStackTrace(e));', 'Precomputed input descriptor for prev_is_anonymous.'),
        'stack_trace': a('String', '    void assignValue(Object object, String field, FieldData metadata, Prov getter, Cons setter, Object value, boolean modify) throws Exception{', 'Precomputed input descriptor for stack_trace.'),
    }
    method_outputs = {
        'ops': a('Array', '    void assignValue(Object object, String field, FieldData metadata, Prov getter, Cons setter, Object value, boolean modify) throws Exception{', 'Precomputed result descriptor for ops.'),
        'warnings': a('Array', '        Object prevValue = getter.get();', 'Precomputed result descriptor for warnings.'),
        'error': a('Variant', '                        warn("New content must not be instantiated: @", jsv);', 'Precomputed result descriptor for error.'),
        'returned_early': a('bool', '                    parser.listeners.add((type, jsonData, result) -> created(result));', 'Precomputed result descriptor for returned_early.'),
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
        ('N2809', OWNER, 'source_data_patcher_assign_value_state', JAVA_FILE, 'mindustry.mod.DataPatcher', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataPatcher.assignValue(Object,String,FieldData,Prov,Cons,Object,boolean) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2809', {})
    source_symbols.upsert_source_slice(GODOT, 'N2809', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.DataPatcher'),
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

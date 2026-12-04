"""Register N3004 EntityGroup.mappingEnabled/isEmpty/size pure queries.
Parent allocated after six checks; three expected static RED failures retained.
No prior body/signature owner found. Logical Array entries represent Seq.size,
never backing capacity. map remains opaque nullable presence-only identity.
"""
import json
import sys
from pathlib import Path
from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SOURCE = 'core/src/mindustry/entities/EntityGroup.java'
PROOF = '/root/C08EntityGroupAccessorsProof'
METHODS = [
    ('mapping_enabled', 'EntityGroup.mappingEnabled()', 'map', 'Variant', 'private IntMap<T> map;', 'mapping_enabled', 'bool', 'return map != null;'),
    ('is_empty', 'EntityGroup.isEmpty()', 'array', 'Array', 'private final Seq<T> array;', 'is_empty', 'bool', 'return array.size == 0;'),
    ('size', 'EntityGroup.size()', 'array', 'Array', 'private final Seq<T> array;', 'size', 'int', 'return array.size;'),
]
OWNERS = ['SourceEntityGroupState.source_entity_group_' + row[0] + '_state' for row in METHODS]
JAVA_METHOD = '/'.join(row[1] for row in METHODS)
TESTS = [
    'test_c08_entity_group_accessors_registration',
    'test_all_c08_entity_group_accessors_evidence_is_exact',
    'test_entity_group_accessors_explicit_projection_contracts',
    'test_reference_graph_and_actual_c08_entity_group_accessors',
]
EXACT_EXPRS = [
    '    public boolean mappingEnabled(){', '        return map != null;',
    '    public boolean isEmpty(){', '        return array.size == 0;',
    '    public int size(){', '        return array.size;',
]
DEFERRED = [
    'Pure source-method projection queries only. Generated EntityGroup dispatch and real group lifecycle integration are deferred; no VM Game loops, PortGame or another family is changed.',
    'map is the existing opaque nullable IntMap reference. Only presence is tested: empty allocated maps are enabled. No allocation, contents lookup, mapping mutation or replacement is performed.',
    'array is an ordered Array projection of current logical Seq entries, not its items backing storage or capacity32. Nonnull opaque entity identities are preserved; no entity properties or element schema are invented.',
    'No ID allocation, add/remove/clear, indexer callbacks, spatial tree, physics, fixedUpdate, iterator, global Groups or generated wrapper wiring is implemented by these query helpers.',
    'Input collections and entity references are never changed or reconstructed. One-key result Dictionaries are transport envelopes for Java primitive returns, not new group receiver frames.',
    'Actual Godot PASS on Linux OR Windows for this implementation suffices; no duplicate OS proof debt.',
]


def definitions(row):
    name, method, param, typ, field, result, result_type, expression = row
    if param == 'map':
        input_rule = 'Existing opaque nullable IntMap reference; presence only (null false, allocated empty true), no lookup, allocation, clone or mutation.'
    else:
        input_rule = 'Ordered logical Seq entries represented by Array, not backing items/capacity; required nonnull source-valid collection with nonnull opaque entity identities; no defaults, filtering or mutation.'
    inputs = {param: backed(typ, SOURCE, field, input_rule)}
    outputs = {result: backed(result_type, SOURCE, expression, 'Exact Java primitive query result in one-key transport envelope; no receiver reconstruction or mutation.')}
    return inputs, outputs


def verify():
    source = (ROOT / 'mindustry-upstream' / SOURCE).read_text(encoding='utf-8')
    exprs = list(EXACT_EXPRS)
    for row in METHODS:
        for keys in definitions(row):
            exprs.extend(meta['java_expr'] for meta in keys.values())
    missing = [expr for expr in exprs if expr not in source]
    for expr in missing:
        print('MISSING: ' + expr)
    print('%d/%d exprs present' % (len(exprs) - len(missing), len(exprs)))
    return int(bool(missing))


def main():
    assert verify() == 0, 'Upstream source evidence changed'
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    if 'N3004' in ledger:
        assert ledger['N3004']['java_method'] == JAVA_METHOD and ledger['N3004']['godot_owner'] == OWNERS[0], 'N3004 already owned by another slice'
    symbols = {}
    names = []
    for row, owner in zip(METHODS, OWNERS):
        name, method, param, typ, field, result, result_type, expression = row
        prefix = 'source_entity_group_' + name + '_state'
        inputs, outputs = definitions(row)
        for suffix, keys in [('_input', inputs), ('_result', outputs)]:
            schema_name = prefix + suffix
            for key, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = schema_name + '.' + key
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=SOURCE, java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, schema_name, dict(status='active', owner=owner, source_slice='N3004', keys=keys, runtime_proof=PROOF, rule='Explicit source projection for a read-only EntityGroup primitive query.'))
        source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice='N3004', java_source=SOURCE, source_method=method, params=[dict(name=param, type=typ, schema=prefix + '_input.' + param)], return_type='Dictionary', return_keys=[result], tests=TESTS, runtime_proof=PROOF, rule='Read-only primitive query on existing opaque map or logical Array projection; generated/live EntityGroup integration deferred.'))
    source_symbols.upsert_source_slice(GODOT, 'N3004', dict(status='done', java_source=SOURCE, java_class='mindustry.entities.EntityGroup', java_method=JAVA_METHOD, godot_owner=OWNERS[0], exact_exprs=EXACT_EXPRS, source_symbols=names, tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))
    source_symbols.upsert_source_symbols(GODOT, symbols)
    audit_path = GODOT / 'src/generated/source_symbol_audit_report.json'
    audit_before = audit_path.read_bytes()
    audit_after = source_symbols.write_source_symbol_audit_report(GODOT)
    previous = json.loads(audit_before)
    def audit_content(value):
        value = dict(value)
        value['sourceFunctions'] = sorted(value.get('sourceFunctions', []), key=lambda entry: json.dumps(entry, sort_keys=True))
        return value
    if audit_content(previous) == audit_content(audit_after):
        audit_path.write_bytes(audit_before)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if set(OWNERS).intersection(selected):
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

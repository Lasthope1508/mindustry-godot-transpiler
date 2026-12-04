"""Register N3006 EntityGroup.nextId/checkNextId static counter methods.
Parent allocated after fresh six checks. Three expected static REDs retained.
Parent revised checkNextId to canonical native void before implementation;
no empty Dictionary result or validator change is required.
Java int32 arithmetic adapter implements id+1 wrap BEFORE integer max. Local
_entity_group_java_int32/value/low_bits are semantic adapter names, not Java
fields or a new state model. Transport local/result id exposes lastId++ only.
"""
import json
import sys
from pathlib import Path
from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SOURCE = 'core/src/mindustry/entities/EntityGroup.java'
PROOF = '/root/C08EntityGroupIdCounterProof'
NEXT = 'SourceEntityGroupState.source_entity_group_next_id_state'
CHECK = 'SourceEntityGroupState.source_entity_group_check_next_id_state'
OWNERS = [NEXT, CHECK]
JAVA_METHOD = 'EntityGroup.nextId()/EntityGroup.checkNextId(int id)'
TESTS = [
    'test_c08_entity_group_id_counter_registration',
    'test_all_c08_entity_group_id_counter_evidence_is_exact',
    'test_entity_group_id_counter_shared_static_int32_contract',
    'test_reference_graph_and_actual_c08_entity_group_id_counter',
]
EXACT_EXPRS = [
    '    public static int nextId(){',
    '        if(lastId >= Integer.MAX_VALUE - 2) lastId = 0;',
    '        return lastId++;',
    '    public static void checkNextId(int id){',
    '        lastId = Math.max(lastId, id + 1);',
]
DEFERRED = [
    'Both methods mutate the SAME explicit shared class-static Dictionary frame with required lastId:int32. This is not an instance receiver, per-group allocator, hidden singleton, fresh counter or cloned state. Static initializer zero is source evidence, never a missing-key/default reset.',
    'nextId resets at Integer.MAX_VALUE-2 (2147483645), returns post-reset preincrement lastId through id transport, then stores lastId+1. Transport local id is not an invented Java field/local. Negative source-valid int32 states are retained and incremented normally.',
    'checkNextId is actual GDScript void, matching Java void and canonical existing contracts; no result schema or fabricated return envelope. Wrap id+1 to signed32 BEFORE maxi with existing lastId. MAX_INT+1 becomes MIN_INT; no saturation or float conversion.',
    'Local _entity_group_java_int32(value) and low_bits are explicitly scoped arithmetic semantic-adapter names, not source state or independently ported Java methods. Mask low32 bits then subtract2^32 when bit31 is set; adapter arithmetic is backed by id+1 Java int semantics. Threshold2147483645 derives from exact Integer.MAX_VALUE-2.',
    'Generated static dispatch, actual class-global wiring, EntityComp initialization/N1899 BuildingComp callbacks, ID-map integration and concurrency guarantees are deferred. N1899 owns invocation scheduling only, not these source bodies; no twin registration required.',
    'Existing N3004/N3005 methods and schemas are unchanged. Other frame extension keys/identities are untouched. Unsynchronized source can reuse IDs after reset: no global uniqueness/atomicity claim. Actual Godot PASS on Linux OR Windows suffices, no duplicate OS debt.',
]


def definitions():
    def a(typ, expr, rule, **extra):
        return backed(typ, SOURCE, expr, rule, **extra)
    frame = {'lastId': a('int', 'private static int lastId = 0;', 'Required shared class-static signed int32 counter (-2147483648..2147483647); zero initializer is initial class state, not helper default. Both methods mutate this field and preserve all extensions.')}
    next_input = {'frame': a('Dictionary', 'public static int nextId(){', 'Required SAME shared class-static frame, never a per-instance receiver/copy; no missing lastId default or counter reconstruction.', schema='source_entity_group_static_frame')}
    next_output = {'id': a('int', 'return lastId++;', 'Java int primitive after any threshold reset and before increment. Transport id/result local is not source state. Counter mutation occurs on the supplied shared frame.')}
    check_input = {
        'frame': a('Dictionary', 'public static void checkNextId(int id){', 'Required SAME shared class-static frame used by nextId; mutate lastId only and preserve frame/extension identities.', schema='source_entity_group_static_frame'),
        'id': a('int', 'lastId = Math.max(lastId, id + 1);', 'Required source id signed int32. Local semantic adapter _entity_group_java_int32(value), temporary low_bits, wrap id+1 to signed32 BEFORE integer maxi. No float, clamp or precomputed candidate input.'),
    }
    return frame, next_input, next_output, check_input


def verify():
    source = (ROOT / 'mindustry-upstream' / SOURCE).read_text(encoding='utf-8')
    exprs = list(EXACT_EXPRS)
    for keys in definitions():
        exprs.extend(meta['java_expr'] for meta in keys.values())
    missing = [expr for expr in exprs if expr not in source]
    for expr in missing:
        print('MISSING: ' + expr)
    print('%d/%d exprs present' % (len(exprs) - len(missing), len(exprs)))
    return int(bool(missing))


def main():
    assert verify() == 0, 'Upstream source evidence changed'
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    if 'N3006' in ledger:
        assert ledger['N3006']['java_method'] == JAVA_METHOD and ledger['N3006']['godot_owner'] == NEXT, 'N3006 belongs to another slice'
    frame, next_input, next_output, check_input = definitions()
    symbols = {}
    names = []
    rows = [
        ('source_entity_group_static_frame', NEXT, 'EntityGroup.nextId()/EntityGroup.checkNextId(int id)', frame, OWNERS),
        ('source_entity_group_next_id_state_input', NEXT, 'EntityGroup.nextId()', next_input, [NEXT]),
        ('source_entity_group_next_id_state_result', NEXT, 'EntityGroup.nextId()', next_output, [NEXT]),
        ('source_entity_group_check_next_id_state_input', CHECK, 'EntityGroup.checkNextId(int id)', check_input, [CHECK]),
    ]
    for name, owner, method, keys, used_by in rows:
        for field, meta in keys.items():
            meta['used_by'] = list(used_by)
            symbol = name + '.' + field
            names.append(symbol)
            symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=SOURCE, java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
        source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice='N3006', keys=keys, runtime_proof=PROOF, rule='Explicit shared static EntityGroup counter with Java signed32 arithmetic and preserved identities.'))
    source_symbols.upsert_source_api_contract(GODOT, NEXT, dict(status='active', source_slice='N3006', java_source=SOURCE, source_method='EntityGroup.nextId()', params=[dict(name='frame', type='Dictionary', schema='source_entity_group_next_id_state_input.frame')], return_type='Dictionary', return_keys=['id'], tests=TESTS, runtime_proof=PROOF, rule='Mutate shared static lastId with threshold reset then postincrement; id transport is the preincrement Java int, not a new state field.'))
    source_symbols.upsert_source_api_contract(GODOT, CHECK, dict(status='active', source_slice='N3006', java_source=SOURCE, source_method='EntityGroup.checkNextId(int id)', params=[dict(name='frame', type='Dictionary', schema='source_entity_group_check_next_id_state_input.frame'), dict(name='id', type='int', schema='source_entity_group_check_next_id_state_input.id')], return_type='void', return_keys=[], tests=TESTS, runtime_proof=PROOF, rule='Java void mutation implemented explicitly -> void. Wrap id+1 signed32 in local semantic adapter before integer max; preserve shared static frame and extensions; no result envelope/schema.'))
    source_symbols.upsert_source_slice(GODOT, 'N3006', dict(status='done', java_source=SOURCE, java_class='mindustry.entities.EntityGroup', java_method=JAVA_METHOD, godot_owner=NEXT, exact_exprs=EXACT_EXPRS, source_symbols=names, tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))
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

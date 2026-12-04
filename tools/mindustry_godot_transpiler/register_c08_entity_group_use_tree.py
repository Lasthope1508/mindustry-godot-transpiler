"""Register N3005 EntityGroup.useTree(), Java173-175 at pinned upstream.
Parent six-check allocation approved; three expected static REDs retained.
Own EntityGroup continuation, source body/signature unowned before allocation.
Nullable opaque QuadTree presence only: no allocation, traversal or occupancy.
"""
import json
import sys
from pathlib import Path
from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SOURCE = 'core/src/mindustry/entities/EntityGroup.java'
PROOF = '/root/C08EntityGroupUseTreeProof'
OWNER = 'SourceEntityGroupState.source_entity_group_use_tree_state'
PREFIX = 'source_entity_group_use_tree_state'
TESTS = [
    'test_c08_entity_group_use_tree_registration',
    'test_all_c08_entity_group_use_tree_evidence_is_exact',
    'test_entity_group_use_tree_opaque_nullable_contract',
    'test_reference_graph_and_actual_c08_entity_group_use_tree',
]
EXACT_EXPRS = ['    public boolean useTree(){', '        return tree != null;']
DEFERRED = [
    'Pure source-method state query only. Existing EntityGroup helpers and metadata are preserved; generated useTree dispatch and live-world EntityGroup integration remain deferred.',
    'tree is the existing opaque nullable QuadTree reference. Only reference presence is tested: allocated empty and nonempty tokens both return true. No capacity, bounds, occupancy, map or enabled flag is read.',
    'No tree allocation, reconstruction, mutation, spatial traversal, physics, indexer or VM-family behavior is implemented. The helper does not construct or claim a complete QuadTree object model.',
    'One-key use_tree bool transport envelope represents the Java primitive result, not a group/tree receiver. Input reference identity/content remain untouched.',
    'Actual Godot PASS on Linux OR Windows for this implementation suffices; no duplicate operating-system proof debt.',
]


def definitions():
    inputs = {'tree': backed('Variant', SOURCE, 'private QuadTree tree;', 'Existing opaque nullable QuadTree reference; presence only, including allocated empty references; no contents read, allocation, defaults, clone or mutation.')}
    outputs = {'use_tree': backed('bool', SOURCE, 'return tree != null;', 'True exactly for nonnull existing tree reference; one-key primitive transport envelope, no occupancy test.')}
    return inputs, outputs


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
    if 'N3005' in ledger:
        assert ledger['N3005']['java_method'] == 'EntityGroup.useTree()' and ledger['N3005']['godot_owner'] == OWNER, 'N3005 already owned by another slice'
    inputs, outputs = definitions()
    names = []
    symbols = {}
    for suffix, keys in [('_input', inputs), ('_result', outputs)]:
        name = PREFIX + suffix
        for field, meta in keys.items():
            meta['used_by'] = [OWNER]
            symbol = name + '.' + field
            names.append(symbol)
            symbols[symbol] = dict(status='source-backed', godot_owner=OWNER, godot_symbol=symbol, java_source=SOURCE, java_method='EntityGroup.useTree()', java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
        source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=OWNER, source_slice='N3005', keys=keys, runtime_proof=PROOF, rule='Explicit nullable opaque tree reference presence query, no new QuadTree model.'))
    source_symbols.upsert_source_api_contract(GODOT, OWNER, dict(status='active', source_slice='N3005', java_source=SOURCE, source_method='EntityGroup.useTree()', params=[dict(name='tree', type='Variant', schema=PREFIX + '_input.tree')], return_type='Dictionary', return_keys=['use_tree'], tests=TESTS, runtime_proof=PROOF, rule='Read-only existing opaque nullable QuadTree presence; generated/live integration deferred.'))
    source_symbols.upsert_source_slice(GODOT, 'N3005', dict(status='done', java_source=SOURCE, java_class='mindustry.entities.EntityGroup', java_method='EntityGroup.useTree()', godot_owner=OWNER, exact_exprs=EXACT_EXPRS, source_symbols=names, tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))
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
            if OWNER in selected:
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

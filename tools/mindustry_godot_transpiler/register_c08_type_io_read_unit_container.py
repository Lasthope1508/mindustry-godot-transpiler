"""TypeIO.readUnitContainer(Reads) (N2818, bundled).

TypeIO.readUnitContainer(Reads) is one of the six methods of N2818
(research C8-40 SLOT-B1, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN conditional stream/entity-descriptor frame khi cấp số 2026-12-16 (tiền lệ C8-39 B1/B2 N2795/N2796, B20 N2814) -- recorded here and in deferred.

Frame: read int id + unsigned byte typeID; existing Groups.unit entity only readSync; missing creates via EntityMapping.map(typeID & 0xFF).get(), sets id, add only when id not already used, readSync then snapSync, add + addRemovedEntity when added; result always null; null mapped entity throws after the reads.

GD home: stem convention -- all six in
SourceTypeIOState.gd in Java order
(writeUnitContainer 346, readUnitContainer 353,
readUnit 399, readPosEntity 436, readEntity 444,
readBuilding 452; after readAbilities 341,
interleaved with the N2711/N2713 write family).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD f5d35549 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix and
shorthand forms too), the decl+body pair 0-hit in
every slice's exact_exprs (lines already owned by
N2814/N2654 are not re-claimed), the registry has
0 `source_type_io_read_unit_container_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
TypeIO.readUnitContainer(Reads). The other methods of the bundle have their
own register scripts and merge into the SAME
N2818 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOReadUnitContainerProof'
OWNER = 'SourceTypeIOState.source_type_io_read_unit_container_state'
TESTS = ['test_c08_type_io_read_unit_container_registration', 'test_all_c08_type_io_read_unit_container_input_evidence_is_exact', 'test_type_io_read_unit_container_state', 'test_reference_graph_and_actual_c08_type_io_read_unit_container']
SLICE_SOURCES = [
    'core/src/mindustry/io/TypeIO.java',
]
EXACT_EXPRS = ['    public static UnitSyncContainer readUnitContainer(Reads read){', '        int id = read.i();', '        int typeID = read.ub();', '        Unit entity = Groups.unit.getByID(id);', '        boolean add = false, created = false;', '        if(entity == null){', '            entity = (Unit)EntityMapping.map(typeID & 0xFF).get();', '            entity.id(id);', '                add = true;', '            created = true;', '        if(created){', '        if(add){', '            entity.add();', '        return null; //no need to actually return anything']
JAVA_METHOD = 'TypeIO.readUnitContainer(Reads)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TypeIO.readUnitContainer(Reads) Windows Godot proof -- debt in GOAL.md section 5: the N2818 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.readUnitContainer(Reads) is CLEAN, verified FREE-check 6 steps at HEAD f5d35549 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, prefix/shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_type_io_read_unit_container_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: stream/entity-descriptor, read int id + unsigned byte typeID; existing Groups.unit entity only readSync; missing creates via EntityMapping.map(typeID & 0xFF).get(), sets id, add only when id not already used, readSync then snapSync, add + addRemovedEntity when added; result always null; null mapped entity throws after the reads. MAIN THREAD XÁC NHẬN conditional stream/entity-descriptor frame khi cấp số 2026-12-16 (tiền lệ C8-39 B1/B2 N2795/N2796, B20 N2814) -- recorded here and in deferred. (research C8-40 SLOT-B1)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2818 bundle (TypeIO.writeUnitContainer(Writes,UnitSyncContainer), TypeIO.readUnitContainer(Reads), TypeIO.readUnit(Reads), TypeIO.readPosEntity(Reads), TypeIO.readEntity(Reads), TypeIO.readBuilding(Reads)) have their own register scripts and merge into the SAME N2818 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- all six in SourceTypeIOState.gd in Java order writeUnitContainer 346/readUnitContainer 353/readUnit 399/readPosEntity 436/readEntity 444/readBuilding 452 (after readAbilities 341, interleaved with the N2711/N2713 write family). Canonical-only: io/ has no /type/, no mirror.', 'Four body lines (isEntityUsed guard, readSync, snapSync, addRemovedEntity) are already exact_exprs of N2814 as dependency evidence and are NOT re-claimed here; decl is 0-hit, so no twin.']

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
        'id': a('int', '        int id = read.i();', 'Already-read unit id.'),
        'type_id': a('int', '        int typeID = read.ub();', 'Already-read unsigned byte type id.'),
        'existing_entity': a('Variant', '        Unit entity = Groups.unit.getByID(id);', 'Groups.unit lookup callee result token, null when missing.'),
        'mapped_entity': a('Variant', '            entity = (Unit)EntityMapping.map(typeID & 0xFF).get();', 'EntityMapping create callee result token.'),
        'is_entity_used': a('bool', '                add = true;', 'netClient.isEntityUsed(id) callee result; only evaluated when created.'),
    }
    method_outputs = {
        'ops': a('Array', '        int id = read.i();', 'Stream descriptor ops in Java order.'),
        'result': a('Variant', '        return null; //no need to actually return anything', 'Always null, bug-faithful.'),
        'entity': a('Variant', '        Unit entity = Groups.unit.getByID(id);', 'Existing or created entity token.'),
        'created': a('bool', '            created = true;', 'Whether a new entity was created.'),
        'added': a('bool', '                add = true;', 'Whether the created entity was added.'),
        'is_entity_used_checked': a('bool', '                add = true;', 'Whether isEntityUsed was evaluated (created branch only).'),
        'throws': a('bool', '            entity.id(id);', 'Whether a null mapped entity threw.'),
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
        ('N2818', OWNER, 'source_type_io_read_unit_container_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.readUnitContainer(Reads) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.readUnitContainer(Reads) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2818', {})
    source_symbols.upsert_source_slice(GODOT, 'N2818', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.TypeIO'),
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

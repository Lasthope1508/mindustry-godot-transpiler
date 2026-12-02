"""Register ContentLoader.unitCommand(int) (N2571).

ContentLoader.unitCommand(int)
(ContentLoader.java:388-390) is one slice (batch
C8-15 SLOT-C, the last slot of the eighth Phase-2
batch): a pure delegate into getByID (N2551,
already pushed, GD
source_content_loader_get_by_id_state at
SourceContentRegistryRuntimeState.gd) with the
type fixed to ContentType.unitCommand (ordinal 16,
the seventeenth declared constant in
ctype/ContentType.java -- item=0, block=1,
mech_UNUSED=2, bullet=3, liquid=4, status=5,
unit=6, weather=7, effect_UNUSED=8, sector=9,
loadout_UNUSED=10, typeid_UNUSED=11, error=12,
planet=13, ammo_UNUSED=14, team=15,
unitCommand=16, unitStance=17). NO logic is
copied: the mapper activation triple-condition,
the fallback to contentMap[16][0] (default ID 0)
and the negative-id null all live in the callee
(N2551). If the callee changes, this delegate
follows it with no edit of its own -- the N2552
precedent (Version.isAtLeast(String) delegating
into N2548).

The slice is CLEAN -- no twin-register: the
signature `ContentLoader.unitCommand(int)` is
0-hit in the ledger, the body line `return
getByID(ContentType.unitCommand, id);` is 0-hit in
every slice's exact_exprs, the registry key
`content_loader_unit_command_int` is 0-hit, the GD
symbol is 0-hit, and no slice's deferred_exprs
reserves this method. The closing `    }` in
EXACT_EXPRS is a generic literal shared by many
slices (precedent: N2548/N2549/N2550/N2551/N2558/
N2559/N2562/N2563/N2568 all carry it) -- not a
twin. The `_int` suffix is mandatory:
unitCommand(String) (ContentLoader.java:392-394)
is a different method delegating into getByName
(N2554) and is a spare of batch C8-15 §7.

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493
precedent), placed after
source_content_loader_unit_stance_int_state (N2568)
by Java order (376 < 388). unitStance(String) at
Java 380 and unitCommands() at Java 384 are not
ported yet, so unitStance(int) is the nearest
ported predecessor. One slice source:
ContentLoader.java. This slice is the first
delegate-into-getByID of the unitCommand family
and the LAST remaining int-getByID utility
delegate -- after block(int), liquid(int),
unit(int) and unitStance(int), no int-getByID
utility is left unported (unitCommand(String) and
unitCommands() share the same callee family
getByName/getBy).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
CONTENT_LOADER = 'core/src/mindustry/core/ContentLoader.java'
PROOF = '/root/C08ContentLoaderUnitCommandIntProof'
UNIT_COMMAND_INT_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_unit_command_int_state'
TESTS = ['test_c08_content_loader_unit_command_int_registration', 'test_all_c08_content_loader_unit_command_int_input_evidence_is_exact', 'test_content_loader_unit_command_int_state', 'test_reference_graph_and_actual_c08_content_loader_unit_command_int']
# The slice source the N2571 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public UnitCommand unitCommand(int id){',
    '        return getByID(ContentType.unitCommand, id);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.unitCommand(int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure delegate into N2551 (ContentLoader.java:389): `return getByID(ContentType.unitCommand, id);` -- NO logic is copied into this slice. The mapper activation triple-condition, the fallback to contentMap[16][0] (default ID 0) and the negative-id null all live in source_content_loader_get_by_id_state (N2551, SourceContentRegistryRuntimeState.gd). If the callee changes, this delegate follows it with no edit of its own.',
    'Type fixed to ContentType.unitCommand, ordinal 16 (ContentLoader.java:389, `getByID(ContentType.unitCommand, id)`; ctype/ContentType.java declares item=0, block=1, mech_UNUSED=2, bullet=3, liquid=4, status=5, unit=6, weather=7, effect_UNUSED=8, sector=9, loadout_UNUSED=10, typeid_UNUSED=11, error=12, planet=13, ammo_UNUSED=14, team=15, unitCommand=16, unitStance=17 -- the seventeenth declared constant): the GD function passes the literal 16 to the callee, never a type parameter. The proof pins that id 0 resolves to the first UNIT COMMAND ("move"), not the first item ("copper"), the first block ("stone-wall"), the first liquid ("water") or the first unit ("dagger").',
    'Id semantics are inherited whole from the callee N2551 (ContentLoader.java:242-259): normal branch -- id < 0 or id >= size returns null; mapper branch (temporaryMapper != null AND its per-type entry != null AND length != 0) -- id < 0 returns null, an id past the mapped length OR a null mapped element returns contentMap[unitCommand][0] (default ID 0), NOT null. This slice adds no branch of its own; the proof drives the delegate through every callee branch.',
    'No modContentNameMap fallback (unlike getByName, N2554): unitCommand(int) goes through getByID, which never consults the legacy-name table -- a legacy name has no meaning here, only the numeric id matters. The proof drives ids only, never names.',
    'ContentLoader.unitCommand(int) Windows Godot proof -- debt in GOAL.md section 5: the N2571 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DELEGATE_CALL = '        return getByID(ContentType.unitCommand, id);'


def definitions():
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    unit_command_int_inputs = {
        'id': a('int', '    public UnitCommand unitCommand(int id){', 'The unit command id to look up (ContentLoader.java:388, the parameter `id` of unitCommand(int), passed through untouched to the callee N2551 as its `id` argument; the callee returns null for id < 0 or id >= size in the normal branch).'),
        'content_map': a('Array', DELEGATE_CALL, 'The full contentMap (ContentLoader.java:29, `private Seq<Content>[] contentMap`, indexed by ContentType.ordinal()); the callee N2551 reads contentMap[16] (the unit command Seq, each entry an Array of unit command identifiers in id order) and its element [0] as the default -- passed through untouched by this delegate.'),
        'temporary_mapper': a('Array', DELEGATE_CALL, 'The temporaryMapper (ContentLoader.java:31, `private MappableContent[][] temporaryMapper`, held only while a data patcher maps ids); the callee N2551 reads temporaryMapper[16] when the triple condition holds -- null, a null per-type entry, or an empty per-type entry all fall through to the normal branch -- passed through untouched by this delegate.'),
    }
    unit_command_int_outputs = {
        'content': a('Variant', DELEGATE_CALL, 'The UnitCommand for the id (ContentLoader.java:389, the UnitCommand returned by the delegate call to getByID(ContentType.unitCommand, id); the callee returns the element itself (passthrough) in the normal and mapper branches, contentMap[16][0] on a mapper fallback, or null for an invalid id).'),
    }
    return unit_command_int_inputs, unit_command_int_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
    unit_command_int_inputs, unit_command_int_outputs = definitions()

    entries = [
        ('N2571', UNIT_COMMAND_INT_OWNER, 'source_content_loader_unit_command_int_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, unit_command_int_inputs, unit_command_int_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.unitCommand(int) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.unitCommand(int) state from ContentLoader.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2571'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2571', dict(status='done', java_source=CONTENT_LOADER, java_class='mindustry.core.ContentLoader', java_method=JAVA_METHOD, godot_owner=UNIT_COMMAND_INT_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2571'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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

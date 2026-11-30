"""Register ContentLoader.getByID(ContentType, int) (N2551).

ContentLoader.getByID(ContentType, int)
(ContentLoader.java:242-259) is one slice (batch
C8-9 SLOT-A, the first Phase-2 batch after C8-8):
a pure lookup on the frame -- contentMap and
temporaryMapper are arrays indexed by
ContentType.ordinal(), each entry an Array of
content identifiers for that type (the whole class
ContentLoader is 0-hit in the ledger, so this slice
is CLEAN -- no twin-register, no deferred reserves
it).

Traps, all pinned by the proof (draft C8-9 §1):
(a) the mapper branch fires only when
temporaryMapper != null AND temporaryMapper[type]
!= null AND its length != 0 -- a per-type mapper
of [] falls through to the normal branch, and so
does a null per-type entry; (b) inside the mapper
branch id < 0 -> null, but an id past the length
OR a null element falls back to
contentMap[type].get(0) (default ID 0), NOT null
-- unlike the normal branch, where id >= size or
id < 0 -> null; (c) the returned content is the
element itself (passthrough -- Java returns the
reference, the frame returns the element).

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493
precedent), placed after
source_team_entry_get_content_type_state. One slice
source: ContentLoader.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
CONTENT_LOADER = 'core/src/mindustry/core/ContentLoader.java'
PROOF = '/root/C08ContentLoaderGetByIdProof'
GET_BY_ID_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_get_by_id_state'
TESTS = ['test_c08_content_loader_get_by_id_registration', 'test_all_c08_content_loader_get_by_id_input_evidence_is_exact', 'test_content_loader_get_by_id_state', 'test_reference_graph_and_actual_c08_content_loader_get_by_id']
# The slice source the N2551 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public <T extends Content> T getByID(ContentType type, int id){',
    '        if(temporaryMapper != null && temporaryMapper[type.ordinal()] != null && temporaryMapper[type.ordinal()].length != 0){',
    '            //-1 = invalid content',
    '            if(id < 0){',
    '            if(temporaryMapper[type.ordinal()].length <= id || temporaryMapper[type.ordinal()][id] == null){',
    '                return (T)contentMap[type.ordinal()].get(0); //default value is always ID 0',
    '            return (T)temporaryMapper[type.ordinal()][id];',
    '        if(id >= contentMap[type.ordinal()].size || id < 0){',
    '        return (T)contentMap[type.ordinal()].get(id);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.getByID(ContentType, int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Mapper activation triple-condition (ContentLoader.java:244): `if(temporaryMapper != null && temporaryMapper[type.ordinal()] != null && temporaryMapper[type.ordinal()].length != 0)` -- all three must hold; a per-type mapper of [] (empty length) or a null per-type entry falls through to the normal branch. The GD function keeps the three-part test, pinned by the proof (empty mapper and null mapper entry both take the normal branch).',
    'Mapper-branch fallback to ID 0 (ContentLoader.java:250): `if(temporaryMapper[type.ordinal()].length <= id || temporaryMapper[type.ordinal()][id] == null){ return (T)contentMap[type.ordinal()].get(0); }` -- an id past the mapped length OR a null mapped element returns contentMap[type].get(0) (default value is always ID 0), NOT null -- unlike the normal branch. The GD function keeps the `content_map[type_ordinal][0]` fallback, pinned by the proof (mapped null and over-length id both return the first content).',
    'Mapper-branch negative id (ContentLoader.java:246-248): `if(id < 0){ return null; }` -- id < 0 returns null even inside the mapper branch, before the fallback is considered. The GD function keeps the `id < 0` test first inside the mapper branch, pinned by the proof (-1 and -5 both return null under a live mapper).',
    'Normal-branch bounds and passthrough (ContentLoader.java:256-259): `if(id >= contentMap[type.ordinal()].size || id < 0){ return null; } return (T)contentMap[type.ordinal()].get(id);` -- the normal branch returns null when id >= size or id < 0, else the element itself (passthrough -- Java returns the reference, the frame returns the element). The GD function keeps the bounds test and the passthrough return, pinned by the proof.',
    'ContentLoader.getByID(ContentType, int) Windows Godot proof -- debt in GOAL.md section 5: the N2551 proof runs headless on Linux here and waits for a Windows Godot run.',
]

MAPPER_COND = '        if(temporaryMapper != null && temporaryMapper[type.ordinal()] != null && temporaryMapper[type.ordinal()].length != 0){'


def definitions():
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    get_by_id_inputs = {
        'type_ordinal': a('int', MAPPER_COND, 'The ContentType ordinal selecting the content list (ContentLoader.java:244, `type.ordinal()` indexes both contentMap and temporaryMapper; ordinals follow the ContentType declaration order in ctype/ContentType.java -- item=0, block=1, bullet=3, liquid=4, unit=6, team=15 -- and are passed here as a plain int, never inferred).'),
        'id': a('int', '        if(id >= contentMap[type.ordinal()].size || id < 0){', 'The content id to look up (ContentLoader.java:256, the `id` parameter; id >= size or id < 0 returns null in the normal branch, and id < 0 returns null in the mapper branch too).'),
        'content_map': a('Array', '        return (T)contentMap[type.ordinal()].get(id);', 'The full contentMap (ContentLoader.java:29, `private Seq<Content>[] contentMap`, indexed by ContentType.ordinal()); each entry is an Array of content identifiers (strings) for that type, in id order -- the frame model of the per-type Seq.'),
        'temporary_mapper': a('Variant', MAPPER_COND, 'The temporary mapper (ContentLoader.java:31, `private MappableContent[][] temporaryMapper`): null, or an Array indexed by ContentType.ordinal() whose entries are null or an Array of content identifiers (which may contain nulls) -- the frame model of the per-type mapped ids, used only while a data patcher holds it.'),
    }
    get_by_id_outputs = {
        'content': a('Variant', '        return (T)contentMap[type.ordinal()].get(id);', 'The looked-up content (ContentLoader.java:242-259, the whole method: the mapped element in the mapper branch, contentMap[type].get(0) when the mapper falls back, the element itself in the normal branch, or null when the id is invalid in either branch -- a content identifier string, or null).'),
    }
    return get_by_id_inputs, get_by_id_outputs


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
    get_by_id_inputs, get_by_id_outputs = definitions()

    entries = [
        ('N2551', GET_BY_ID_OWNER, 'source_content_loader_get_by_id_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, get_by_id_inputs, get_by_id_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.getByID(ContentType, int) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.getByID(ContentType, int) state from ContentLoader.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2551'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2551', dict(status='done', java_source=CONTENT_LOADER, java_class='mindustry.core.ContentLoader', java_method=JAVA_METHOD, godot_owner=GET_BY_ID_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2551'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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

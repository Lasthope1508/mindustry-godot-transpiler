"""Register ContentLoader.getByName(ContentType, String) (N2554).

ContentLoader.getByName(ContentType, String)
(ContentLoader.java:228-240) is one slice (batch
C8-10 SLOT-A, the first Phase-2 batch after C8-9):
a pure lookup on the frame -- the per-type
contentNameMap entry (ContentLoader.java:28,
ObjectMap<String, MappableContent>[] indexed by
ContentType.ordinal()) is a Dictionary name ->
content identifier (or null when the per-type map
is absent), and the static modContentNameMap
(SaveFileReader.java:70, legacy -> current block
names) is a precomputed Dictionary input.

Traps, all pinned by the proof (draft C8-10 §1):
(a) name == null returns null BEFORE anything
else -- before touching the per-type map, and
before the fallback; (b) a null per-type map
returns null, a separate branch after the name
check; (c) the legacy-name fallback applies ONLY
when type == ContentType.block -- other types
never consult the fallback even when the name is
in the table; (d) modContentNameMap.get(name,
name) keeps the name itself when absent from the
fallback table -- it never returns null; (e) a
name absent from the per-type map returns null
(ObjectMap.get default); (f) the returned content
is the element itself (passthrough -- Java returns
the reference, the frame returns the element).

The guard literal `if(name == null) return null;`
also appears in N2331 (SoundControl.findMusic)
as a shared generic literal, NOT a twin -- that
slice stores it without indentation, and the
method body as a whole is 0-hit in the ledger, so
this slice is CLEAN -- no twin-register, no
deferred reserves it.

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493/N2551
precedent), placed BETWEEN
source_content_loader_transform_name_state
(N2553) and source_content_loader_get_by_id_state
(N2551) per Java order in the class
(transformName 184 < getByName 228 < getByID
242). One slice source for the method itself
(ContentLoader.java); the fallback table is
declared in SaveFileReader.java, cited as the
java_source of the fallback_map input. One slice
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
SAVE_FILE_READER = 'core/src/mindustry/io/SaveFileReader.java'
PROOF = '/root/C08ContentLoaderGetByNameProof'
GET_BY_NAME_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_get_by_name_state'
TESTS = ['test_c08_content_loader_get_by_name_registration', 'test_all_c08_content_loader_get_by_name_input_evidence_is_exact', 'test_content_loader_get_by_name_state', 'test_reference_graph_and_actual_c08_content_loader_get_by_name']
# The slice source the N2554 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public <T extends MappableContent> T getByName(ContentType type, String name){',
    '        if(name == null) return null;',
    '        var map = contentNameMap[type.ordinal()];',
    '        if(map == null) return null;',
    '            name = SaveVersion.modContentNameMap.get(name, name);',
    '        return (T)map.get(name);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.getByName(ContentType, String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Null-name guard first (ContentLoader.java:229): `if(name == null) return null;` -- a null name returns null BEFORE anything else, before touching the per-type map and before the fallback. The GD function keeps the `name == null` test first, pinned by the proof (null name returns null for block, item, and null-map frames). The same guard literal also appears in N2331 (SoundControl.findMusic) as a shared generic literal, NOT a twin.',
    'Null per-type map (ContentLoader.java:232): `if(map == null) return null;` -- contentNameMap[type.ordinal()] may be null (ContentLoader.java:28, the array is allocated per ordinal in the ctor but a slot may stay null in a synthetic frame); a null map returns null in its own branch after the name check. The GD function keeps the `name_map == null` test second, pinned by the proof.',
    'Block-only fallback (ContentLoader.java:235-237): `if(type == ContentType.block){ name = SaveVersion.modContentNameMap.get(name, name); }` -- the legacy-name fallback applies ONLY when type == ContentType.block (ordinal 1, the second declared constant in ContentType.java); other types never consult the fallback even when the name is in the table. The GD function keeps the `type_ordinal == 1` test, pinned by the proof (item type keeps "water" unmapped while block type maps it to "shallow-water").',
    'Fallback keeps the name when absent (ContentLoader.java:236): `SaveVersion.modContentNameMap.get(name, name)` -- the fallback map (SaveFileReader.java:70, `public static final ObjectMap<String, String> modContentNameMap`, legacy -> current block names like "water" -> "shallow-water") returns the name itself as the default when the name is absent, never null; the lookup then proceeds with the unchanged name. The GD function keeps the `fallback_map.get(name, name)` call, pinned by the proof ("copper" stays "copper" under block type).',
    'ContentLoader.getByName(ContentType, String) Windows Godot proof -- debt in GOAL.md section 5: the N2554 proof runs headless on Linux here and waits for a Windows Godot run.',
]

MAP_LINE = '        var map = contentNameMap[type.ordinal()];'
NULL_NAME_LINE = '        if(name == null) return null;'
FALLBACK_LINE = '            name = SaveVersion.modContentNameMap.get(name, name);'
RETURN_LINE = '        return (T)map.get(name);'


def definitions():
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    get_by_name_inputs = {
        'type_ordinal': a('int', MAP_LINE, 'The ContentType ordinal selecting the per-type name map (ContentLoader.java:230, `type.ordinal()` indexes contentNameMap; ordinals follow the ContentType declaration order in ctype/ContentType.java -- item=0, block=1, bullet=3, liquid=4, unit=6, team=15 -- and are passed here as a plain int, never inferred; the block-only fallback test keys on ordinal 1).'),
        'name': a('Variant', NULL_NAME_LINE, 'The content name to look up (ContentLoader.java:228, the `name` parameter; null returns null before anything else -- the frame takes a Variant so null is representable, like the N2548 version_string input).'),
        'name_map': a('Variant', MAP_LINE, 'The per-type contentNameMap entry (ContentLoader.java:28, `private ObjectMap<String, MappableContent>[] contentNameMap`, indexed by ContentType.ordinal()): a Dictionary name -> content identifier (strings) for that type, or null when the per-type map is absent -- the frame model of the per-type ObjectMap, since Java allows a null slot.'),
        'fallback_map': a('Dictionary', '    public static final ObjectMap<String, String> modContentNameMap = ObjectMap.of(', 'The legacy-name fallback table (SaveFileReader.java:70, `public static final ObjectMap<String, String> modContentNameMap`, consulted via SaveVersion since SaveVersion extends SaveFileReader): a Dictionary of legacy -> current block names ("water" -> "shallow-water", "craters" -> "crater-stone", "slag" -> "molten-slag"), passed in as a precomputed input and consulted only for ContentType.block.', source=SAVE_FILE_READER),
    }
    get_by_name_outputs = {
        'content': a('Variant', RETURN_LINE, 'The looked-up content (ContentLoader.java:239, the whole method: the element itself from the per-type map after the optional block fallback, or null when the name is null, the per-type map is null, or the (possibly remapped) name is absent from the map -- a content identifier string, or null).'),
    }
    return get_by_name_inputs, get_by_name_outputs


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
    get_by_name_inputs, get_by_name_outputs = definitions()

    entries = [
        ('N2554', GET_BY_NAME_OWNER, 'source_content_loader_get_by_name_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, get_by_name_inputs, get_by_name_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.getByName(ContentType, String) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.getByName(ContentType, String) state from ContentLoader.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2554'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2554', dict(status='done', java_source=CONTENT_LOADER, java_class='mindustry.core.ContentLoader', java_method=JAVA_METHOD, godot_owner=GET_BY_NAME_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2554'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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

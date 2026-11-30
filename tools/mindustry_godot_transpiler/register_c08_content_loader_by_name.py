"""Register ContentLoader.byName(String) (N2555).

ContentLoader.byName(String)
(ContentLoader.java:214-216) is one slice (batch
C8-10 SLOT-B, the second slot of the Phase-2
batch after C8-9): a pure global lookup on the
frame -- the global nameMap (ContentLoader.java:30,
ObjectMap<String, MappableContent>, every content
type in one map) is a Dictionary name -> content
identifier, passed in as the single precomputed
input.

Traps, all pinned by the proof (draft C8-10 §2):
(a) NO null-check on the name -- Java calls
`nameMap.get(name)` directly; a null name returns
null because no null key is ever put in the map
(content names are non-null strings, put at
ContentLoader.java:206), NOT because of a guard --
the GD function keeps no guard; (b) NO block
fallback -- unlike getByName (N2554), byName never
consults SaveVersion.modContentNameMap, so a legacy
name like "water" returns null when it is absent
from nameMap; (c) the Java docstring warns the
method "can be unreliable": it makes no attempt
to resolve name conflicts -- the last registered
content with a name wins (ContentLoader.java:206,
nameMap.put overwrites), and that is a property of
the precomputed frame, not of this function; (d)
the map is GLOBAL -- a block name and an item name
both resolve through the same lookup, with no type
distinction (unlike the per-type contentNameMap of
getByName); (e) the returned content is the element
itself (passthrough -- Java returns the reference,
the frame returns the element).

This slice is CLEAN -- no twin-register: the
method body as a whole is 0-hit in the ledger
(java_method exact 0-hit, both body literals
0-hit), and no deferred reserves it. It differs
from getByName (N2554) and getByID (N2551) in
kind: a global lookup with no type and no
fallback, versus per-type lookups.

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493/N2551
precedent), placed BETWEEN
source_content_loader_transform_name_state
(N2553) and source_content_loader_get_by_name_state
(N2554) per Java order in the class
(transformName 184 < byName 214 < getByName 228).
One slice source: ContentLoader.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
CONTENT_LOADER = 'core/src/mindustry/core/ContentLoader.java'
PROOF = '/root/C08ContentLoaderByNameProof'
BY_NAME_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_by_name_state'
TESTS = ['test_c08_content_loader_by_name_registration', 'test_all_c08_content_loader_by_name_input_evidence_is_exact', 'test_content_loader_by_name_state', 'test_reference_graph_and_actual_c08_content_loader_by_name']
# The slice source the N2555 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public @Nullable MappableContent byName(String name){',
    '        return nameMap.get(name);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.byName(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'No null-check (ContentLoader.java:214-215): `return nameMap.get(name);` -- Java calls nameMap.get(name) directly with no `if(name == null)` guard; a null name returns null because no null key is ever put in the map (content names are non-null strings, put at ContentLoader.java:206), NOT because of a guard. The GD function keeps no guard, pinned by the proof (null name returns null).',
    'No block fallback (ContentLoader.java:214-215): unlike getByName (N2554, ContentLoader.java:235-237), byName never consults SaveVersion.modContentNameMap -- a legacy name like "water" returns null when it is absent from nameMap, even though the fallback table maps it. The GD function has no fallback_map input, pinned by the proof (legacy "water" returns null while a real name resolves).',
    'Last registration wins (ContentLoader.java:213, 206): the Java docstring warns the method "can be unreliable" -- it makes no attempt to resolve name conflicts; nameMap.put overwrites, so the last registered content with a name wins. That is a property of the precomputed name_map frame, not of this function -- the GD function only looks the name up, pinned by the proof (a frame built with a duplicate key returns the last value).',
    'Global map, no type distinction (ContentLoader.java:30): `private ObjectMap<String, MappableContent> nameMap` holds every content type in one map, unlike the per-type contentNameMap (ContentLoader.java:28) indexed by ContentType.ordinal() -- a block name and an item name both resolve through the same lookup. The GD function takes no type ordinal, pinned by the proof (cross-type lookup in one map).',
    'ContentLoader.byName(String) Windows Godot proof -- debt in GOAL.md section 5: the N2555 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DECL_LINE = '    public @Nullable MappableContent byName(String name){'
NAME_MAP_LINE = '    private ObjectMap<String, MappableContent> nameMap = new ObjectMap<>();'
RETURN_LINE = '        return nameMap.get(name);'


def definitions():
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    by_name_inputs = {
        'name': a('Variant', DECL_LINE, 'The content name to look up (ContentLoader.java:214, the `name` parameter; Java has no null-check -- a null name returns null because no null key is ever put in the map, so the frame takes a Variant so null is representable, like the N2554 name input).'),
        'name_map': a('Dictionary', NAME_MAP_LINE, 'The global nameMap (ContentLoader.java:30, `private ObjectMap<String, MappableContent> nameMap = new ObjectMap<>()`, every content type in one map, filled at ContentLoader.java:206): a Dictionary name -> content identifier (strings), passed in as a precomputed input -- the frame model of the global ObjectMap.'),
    }
    by_name_outputs = {
        'content': a('Variant', RETURN_LINE, 'The looked-up content (ContentLoader.java:215, the whole method: the element itself from the global name map, or null when the name is absent from the map -- a content identifier string, or null).'),
    }
    return by_name_inputs, by_name_outputs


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
    by_name_inputs, by_name_outputs = definitions()

    entries = [
        ('N2555', BY_NAME_OWNER, 'source_content_loader_by_name_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, by_name_inputs, by_name_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.byName(String) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.byName(String) state from ContentLoader.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2555'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2555', dict(status='done', java_source=CONTENT_LOADER, java_class='mindustry.core.ContentLoader', java_method=JAVA_METHOD, godot_owner=BY_NAME_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2555'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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

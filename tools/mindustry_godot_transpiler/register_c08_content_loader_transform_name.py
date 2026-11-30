"""Register ContentLoader.transformName(String) (N2553).

ContentLoader.transformName(String)
(ContentLoader.java:184-186) is one slice (batch
C8-9 SLOT-C, the third Phase-2 batch after C8-8):
a pure function on the frame -- currentMod is a
precomputed input (null, or the mod name string);
null returns the name unchanged, otherwise the
result is modName + "-" + name.

Traps, all pinned by the proof (draft C8-9 §3):
(a) currentMod == null -> return name unchanged
-- no prefix, no dash added; (b) with a mod, the
result is currentMod.name + "-" + name -- the
dash appears only when a mod is set; (c) name may
be the empty string -- the prefix still applies
with a mod ("" -> "modName-"), and null-mod
still returns "" unchanged; (d) the Java test is
currentMod == null, NOT the mod name being empty
-- an empty-string mod name still prefixes "-"
("" + "-" + name).

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493/N2551
precedent), placed BEFORE
source_content_loader_get_by_id_state per Java
order in the class (transformName 184 < getByID
242). One slice source: ContentLoader.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
CONTENT_LOADER = 'core/src/mindustry/core/ContentLoader.java'
PROOF = '/root/C08ContentLoaderTransformNameProof'
TRANSFORM_NAME_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_transform_name_state'
TESTS = ['test_c08_content_loader_transform_name_registration', 'test_all_c08_content_loader_transform_name_input_evidence_is_exact', 'test_content_loader_transform_name_state', 'test_reference_graph_and_actual_c08_content_loader_transform_name']
# The slice source the N2553 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public String transformName(String name){',
    '        return currentMod == null ? name : currentMod.name + "-" + name;',
    '    }',
]
JAVA_METHOD = 'ContentLoader.transformName(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Null-mod branch (ContentLoader.java:185): `return currentMod == null ? name : currentMod.name + "-" + name;` -- currentMod == null returns the name unchanged, with no prefix and no "-" added. The GD function keeps the `current_mod_name == null` test first, pinned by the proof (null mod returns "copper" and "" unchanged).',
    'Mod prefix with dash (ContentLoader.java:185): `currentMod.name + "-" + name` -- with a mod set, the result is the mod name, a literal "-", then the name; the dash appears only when a mod is set. The GD function keeps the `current_mod_name + "-" + name` concatenation, pinned by the proof ("my-mod" + "copper" -> "my-mod-copper").',
    'Empty name with a mod (ContentLoader.java:185): name may be the empty string -- the prefix still applies ("" -> "my-mod-"), and a null mod still returns "" unchanged. The GD function does not special-case an empty name, pinned by the proof.',
    'Empty mod name still prefixes (ContentLoader.java:185): the Java test is `currentMod == null`, NOT the mod name being empty -- LoadedMod.name is `public final String name` (Mods.java:1263), so an empty-string mod name still prefixes "-" ("" + "-" + name = "-copper"). The GD function treats only null as "no mod", pinned by the proof.',
    'ContentLoader.transformName(String) Windows Godot proof -- debt in GOAL.md section 5: the N2553 proof runs headless on Linux here and waits for a Windows Godot run.',
]

RETURN_LINE = '        return currentMod == null ? name : currentMod.name + "-" + name;'


def definitions():
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    transform_name_inputs = {
        'name': a('String', RETURN_LINE, 'The content name to transform (ContentLoader.java:184, the `name` parameter; returned unchanged when currentMod == null, prefixed with modName + "-" otherwise).'),
        'current_mod_name': a('Variant', RETURN_LINE, 'The current mod name, precomputed from currentMod (ContentLoader.java:30, `private @Nullable LoadedMod currentMod`; LoadedMod.name is `public final String name` at Mods.java:1263): null when currentMod == null, else the mod name string -- the frame model of the nullable LoadedMod, since only its name is read here).'),
    }
    transform_name_outputs = {
        'transformed_name': a('String', RETURN_LINE, 'The transformed name (ContentLoader.java:185, the whole method: the name unchanged when currentMod == null, else currentMod.name + "-" + name).'),
    }
    return transform_name_inputs, transform_name_outputs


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
    transform_name_inputs, transform_name_outputs = definitions()

    entries = [
        ('N2553', TRANSFORM_NAME_OWNER, 'source_content_loader_transform_name_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, transform_name_inputs, transform_name_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.transformName(String) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.transformName(String) state from ContentLoader.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2553'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2553', dict(status='done', java_source=CONTENT_LOADER, java_class='mindustry.core.ContentLoader', java_method=JAVA_METHOD, godot_owner=TRANSFORM_NAME_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2553'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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

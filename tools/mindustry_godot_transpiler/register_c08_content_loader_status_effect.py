"""Register ContentLoader.statusEffect(String) (N2567).

ContentLoader.statusEffect(String)
(ContentLoader.java:332-334) is one slice (batch
C8-14 SLOT-B, the seventh Phase-2 batch after
C8-13): a pure delegate into getByName (N2554,
already pushed, GD
source_content_loader_get_by_name_state at
SourceContentRegistryRuntimeState.gd) with the
type fixed to ContentType.status (ordinal 5, the
sixth declared constant in ctype/ContentType.java
-- item=0, block=1, mech_UNUSED=2, bullet=3,
liquid=4, status=5, unit=6). NO logic is copied:
the null-name guard, the null-map guard, the
block-only fallback and the map lookup all live
in the callee (N2554). If the callee changes,
this delegate follows it with no edit of its own
-- the N2552 precedent (Version.isAtLeast(String)
delegating into N2548).

The slice is CLEAN -- no twin-register: the
signature `ContentLoader.statusEffect(String)` is
0-hit in the ledger, the body line `return
getByName(ContentType.status, name);` is 0-hit in
every slice's exact_exprs, the registry key
`content_loader_status_effect` (exact prefix
`source_content_loader_status_effect_state*`) is
0-hit, the GD symbol is 0-hit, and no slice's
deferred_exprs reserves this method. The closing
`    }` in EXACT_EXPRS is a generic literal
shared by many slices (precedent:
N2548/N2549/N2550/N2551/N2558/N2559/N2562/N2563/
N2564 all carry it) -- not a twin. NO `_string`
suffix: statusEffect has NO int overload (only
one `statusEffect(` in ContentLoader.java), unlike
item/unit/block/liquid -- the draft C8-14 §2
finding. The sibling `statusEffects()` (328-330,
plural, delegate into getBy) is a different
method and a later slot (C8-15 SLOT-A).

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493
precedent), placed after
source_content_loader_liquid_int_state (N2562) and
before source_content_loader_unit_int_state
(N2563) by Java order (312 < 332 < 348).
bullet(int) at Java 324 and statusEffects() at
328 are not ported yet, so liquid(int) is the
nearest ported predecessor. One slice source for
the method itself (ContentLoader.java); the
fallback table is declared in SaveFileReader.java,
cited as the java_source of the fallback_map
input. This slice is the first getByName delegate
of the status family (after item(String) proved
the delegate-into-getByName pattern for a
non-block type).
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
PROOF = '/root/C08ContentLoaderStatusEffectProof'
STATUS_EFFECT_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_status_effect_state'
TESTS = ['test_c08_content_loader_status_effect_registration', 'test_all_c08_content_loader_status_effect_input_evidence_is_exact', 'test_content_loader_status_effect_state', 'test_reference_graph_and_actual_c08_content_loader_status_effect']
# The slice source the N2567 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public StatusEffect statusEffect(String name){',
    '        return getByName(ContentType.status, name);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.statusEffect(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure delegate into N2554 (ContentLoader.java:333): `return getByName(ContentType.status, name);` -- NO logic is copied into this slice. The null-name guard, the null-map guard, the block-only fallback and the map lookup all live in source_content_loader_get_by_name_state (N2554, SourceContentRegistryRuntimeState.gd). If the callee changes, this delegate follows it with no edit of its own.',
    'Type fixed to ContentType.status, ordinal 5 (ContentLoader.java:333, `getByName(ContentType.status, name)`; ctype/ContentType.java:16 declares status as the sixth constant: item=0, block=1, mech_UNUSED=2, bullet=3, liquid=4, status=5): the GD function passes the literal 5 to the callee, never a type parameter. The proof pins that "burning" resolves to the first STATUS ("burning"), not the first item ("copper") or the first block ("stone-wall").',
    'Name semantics are inherited whole from the callee N2554 (ContentLoader.java:228-240): name == null returns null before anything else; a null per-type map returns null in its own branch after the name check; a name absent from the per-type map returns null (ObjectMap.get default). This slice adds no branch of its own; the proof drives the delegate through every callee branch.',
    'No block fallback for status (ContentLoader.java:235-237): the legacy-name fallback `if(type == ContentType.block){ name = SaveVersion.modContentNameMap.get(name, name); }` applies ONLY when type == ContentType.block (ordinal 1) -- here the type is always status, so the fallback NEVER applies (unlike block(String), where it always applies). A name absent from the fallback table keeps itself (get(name, name) never returns null) and is looked up unchanged. The proof pins that "water" stays "water" and resolves through the status map, never remapped to "shallow-water".',
    'ContentLoader.statusEffect(String) Windows Godot proof -- debt in GOAL.md section 5: the N2567 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DELEGATE_CALL = '        return getByName(ContentType.status, name);'
MAP_LINE = '        var map = contentNameMap[type.ordinal()];'
FALLBACK_DECL = '    public static final ObjectMap<String, String> modContentNameMap = ObjectMap.of('


def definitions():
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    status_effect_inputs = {
        'name': a('Variant', '    public StatusEffect statusEffect(String name){', 'The status effect name to look up (ContentLoader.java:332, the parameter `name` of statusEffect(String), passed through untouched to the callee N2554 as its `name` argument; the callee returns null for a null name before anything else -- the frame takes a Variant so null is representable, like the N2548 version_string input).'),
        'name_map': a('Variant', MAP_LINE, 'The per-type contentNameMap entry for status (ContentLoader.java:28, `private ObjectMap<String, MappableContent>[] contentNameMap`, indexed by ContentType.ordinal()): a Dictionary name -> content identifier (strings) for status effects, or null when the per-type map is absent -- the frame model of the per-type ObjectMap, since Java allows a null slot; passed through untouched by this delegate to the callee N2554.'),
        'fallback_map': a('Dictionary', FALLBACK_DECL, 'The legacy-name fallback table (SaveFileReader.java:70, `public static final ObjectMap<String, String> modContentNameMap`, consulted via SaveVersion since SaveVersion extends SaveFileReader): a Dictionary of legacy -> current block names ("water" -> "shallow-water", "craters" -> "crater-stone", "slag" -> "molten-slag"), passed in as a precomputed input and consulted only for ContentType.block -- never for status, since this delegate fixes the type to ordinal 5.', source=SAVE_FILE_READER),
    }
    status_effect_outputs = {
        'content': a('Variant', DELEGATE_CALL, 'The StatusEffect for the name (ContentLoader.java:333, the StatusEffect returned by the delegate call to getByName(ContentType.status, name); the callee returns the element itself (passthrough) when the name is in the per-type map, or null when the name is null, the per-type map is null, or the name is absent from the map).'),
    }
    return status_effect_inputs, status_effect_outputs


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
    status_effect_inputs, status_effect_outputs = definitions()

    entries = [
        ('N2567', STATUS_EFFECT_OWNER, 'source_content_loader_status_effect_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, status_effect_inputs, status_effect_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.statusEffect(String) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.statusEffect(String) state from ContentLoader.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2567'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2567', dict(status='done', java_source=CONTENT_LOADER, java_class='mindustry.core.ContentLoader', java_method=JAVA_METHOD, godot_owner=STATUS_EFFECT_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2567'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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

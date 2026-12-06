"""Register ContentLoader.block(String) (N2597, bundled).

ContentLoader.block(String)
(ContentLoader.java:292-294) is the first of the
four bundled methods of N2597 (batch C8-24
SLOT-B, the getByName String family -- the last
four getByName String delegates): a pure delegate
into getByName (N2554, already pushed, GD
source_content_loader_get_by_name_state at
SourceContentRegistryRuntimeState.gd) with the
type fixed to ContentType.block (ordinal 1, the
second declared constant in
ctype/ContentType.java -- item=0, block=1,
mech_UNUSED=2, bullet=3, liquid=4, status=5,
unit=6). NO logic is copied: the null-name
guard, the null-map guard, the block-only
fallback and the map lookup all live in the
callee (N2554). If the callee changes, this
delegate follows it with no edit of its own --
the N2552 precedent (Version.isAtLeast(String)
delegating into N2548).

The slice is CLEAN -- no twin-register: the
signature `ContentLoader.block(String)` is 0-hit
in the ledger, the body line `return
getByName(ContentType.block, name);` is 0-hit in
every slice's exact_exprs, the registry key
`content_loader_block_string` is 0-hit, the GD
symbol is 0-hit, and no slice's deferred_exprs
reserves this method. The closing `    }` in
EXACT_EXPRS is a generic literal shared by many
slices (precedent: N2548/N2549/N2550/N2551/
N2558/N2559/N2562/N2563 all carry it) -- not a
twin. The `_string` suffix is mandatory:
block(int) (ContentLoader.java:288-290) is a
different method delegating into getByID (N2551)
-- it is a different method, not a twin.

This is the ONLY delegate the block-only
fallback applies to: the callee remaps the name
through SaveVersion.modContentNameMap BEFORE the
lookup when the type is block (ContentLoader.java:
235-237) -- "water" becomes "shallow-water",
"craters" becomes "crater-stone", "slag" becomes
"molten-slag" (SaveFileReader.java:70-76); a name
absent from the table keeps itself. The proof
pins the remap with real block names
("stone-wall", "copper-wall", "duo" from
Blocks.java) and the legacy names.

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493
precedent), placed after
source_content_loader_block_int_state (N2559) and
before source_content_loader_item_string_state
(N2564) by Java order (288 < 292 < 304). One
slice source for the method itself
(ContentLoader.java); the fallback table is
declared in SaveFileReader.java, cited as the
java_source of the fallback_map input. The other
three N2597 methods (unit, unitStance,
unitCommand) have their own register scripts and
merge into the SAME N2597 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent).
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
PROOF = '/root/C08ContentLoaderBlockStringProof'
BLOCK_STRING_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_block_string_state'
TESTS = ['test_c08_content_loader_block_string_registration', 'test_all_c08_content_loader_block_string_input_evidence_is_exact', 'test_content_loader_block_string_state', 'test_reference_graph_and_actual_c08_content_loader_block_string']
# The slice source the N2597 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public Block block(String name){',
    '        return getByName(ContentType.block, name);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.block(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure delegate into N2554 (ContentLoader.java:293): `return getByName(ContentType.block, name);` -- NO logic is copied into this slice. The null-name guard, the null-map guard, the block-only fallback and the map lookup all live in source_content_loader_get_by_name_state (N2554, SourceContentRegistryRuntimeState.gd). If the callee changes, this delegate follows it with no edit of its own.',
    'Type fixed to ContentType.block, ordinal 1 (ContentLoader.java:293, `getByName(ContentType.block, name)`; ctype/ContentType.java declares block=1, the second declared constant): the GD function passes the literal 1 to the callee, never a type parameter. The proof pins that "stone-wall" resolves to the first BLOCK ("stone-wall"), not the first item ("copper") or the first liquid ("water").',
    'Name semantics are inherited whole from the callee N2554 (ContentLoader.java:228-240): name == null returns null before anything else; a null per-type map returns null in its own branch after the name check; a name absent from the per-type map returns null (ObjectMap.get default). This slice adds no branch of its own; the proof drives the delegate through every callee branch.',
    'Block fallback ALWAYS applies for block (ContentLoader.java:235-237): the legacy-name fallback `if(type == ContentType.block){ name = SaveVersion.modContentNameMap.get(name, name); }` fires here because the type is always block -- "water" becomes "shallow-water" and "craters" becomes "crater-stone" before the lookup (SaveFileReader.java:70-76). A name absent from the fallback table keeps itself (get(name, name) never returns null) and is looked up unchanged. The proof pins the remap and that "copper-wall" stays "copper-wall".',
    'ContentLoader.block(String) Windows Godot proof -- debt in GOAL.md section 5: the N2597 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DELEGATE_CALL = '        return getByName(ContentType.block, name);'
MAP_LINE = '        var map = contentNameMap[type.ordinal()];'
FALLBACK_DECL = '    public static final ObjectMap<String, String> modContentNameMap = ObjectMap.of('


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
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    block_string_inputs = {
        'name': a('Variant', '    public Block block(String name){', 'The block name to look up (ContentLoader.java:292, the parameter `name` of block(String), passed through untouched to the callee N2554 as its `name` argument; the callee returns null for a null name before anything else and remaps legacy names through the block-only fallback table -- the frame takes a Variant so null is representable, like the N2548 version_string input).'),
        'name_map': a('Variant', MAP_LINE, 'The per-type contentNameMap entry for block (ContentLoader.java:28, `private ObjectMap<String, MappableContent>[] contentNameMap`, indexed by ContentType.ordinal()): a Dictionary name -> content identifier (strings) for blocks, or null when the per-type map is absent -- the frame model of the per-type ObjectMap, since Java allows a null slot; passed through untouched by this delegate to the callee N2554.'),
        'fallback_map': a('Dictionary', FALLBACK_DECL, 'The legacy-name fallback table (SaveFileReader.java:70, `public static final ObjectMap<String, String> modContentNameMap`, consulted via SaveVersion since SaveVersion extends SaveFileReader): a Dictionary of legacy -> current block names ("water" -> "shallow-water", "craters" -> "crater-stone", "slag" -> "molten-slag"), passed in as a precomputed input and consulted for block -- this delegate fixes the type to ordinal 1, so the fallback ALWAYS applies here.', source=SAVE_FILE_READER),
    }
    block_string_outputs = {
        'content': a('Variant', DELEGATE_CALL, 'The Block for the name (ContentLoader.java:293, the Block returned by the delegate call to getByName(ContentType.block, name); the callee returns the element itself (passthrough) when the (possibly remapped) name is in the per-type map, or null when the name is null, the per-type map is null, or the name is absent from the map).'),
    }
    return block_string_inputs, block_string_outputs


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
    block_string_inputs, block_string_outputs = definitions()

    entries = [
        ('N2597', BLOCK_STRING_OWNER, 'source_content_loader_block_string_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, block_string_inputs, block_string_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.block(String) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.block(String) state from ContentLoader.java.'))
        all_names.extend(names)

    # The N2597 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2597', {})
    source_symbols.upsert_source_slice(GODOT, 'N2597', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), CONTENT_LOADER),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.ContentLoader'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), BLOCK_STRING_OWNER),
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

"""Register ContentLoader.unitCommand(String) (N2597, bundled).

ContentLoader.unitCommand(String)
(ContentLoader.java:392-394) is the fourth of
the four bundled methods of N2597 (batch C8-24
SLOT-B, the getByName String family -- the last
four getByName String delegates): a pure delegate
into getByName (N2554, already pushed, GD
source_content_loader_get_by_name_state at
SourceContentRegistryRuntimeState.gd) with the
type fixed to ContentType.unitCommand (ordinal 16,
the second-to-last declared constant in
ctype/ContentType.java -- item=0, block=1,
mech_UNUSED=2, bullet=3, liquid=4, status=5,
unit=6, weather=7, effect_UNUSED=8, sector=9,
error=12, planet=13, team=15, unitCommand=16,
unitStance=17). NO logic is copied: the
null-name guard, the null-map guard, the
block-only fallback and the map lookup all live
in the callee (N2554). If the callee changes,
this delegate follows it with no edit of its
own -- the N2552 precedent
(Version.isAtLeast(String) delegating into
N2548).

The slice is CLEAN -- no twin-register: the
signature `ContentLoader.unitCommand(String)` is
0-hit in the ledger, the body line `return
getByName(ContentType.unitCommand, name);` is
0-hit in every slice's exact_exprs, the registry
key `content_loader_unit_command_string` is
0-hit, the GD symbol is 0-hit, and no slice's
deferred_exprs reserves this method. The closing
`    }` in EXACT_EXPRS is a generic literal
shared by many slices (precedent: N2548/N2549/
N2550/N2551/N2558/N2559/N2562/N2563 all carry
it) -- not a twin. The `_string` suffix is
mandatory: unitCommand(int)
(ContentLoader.java:388-390) is a different
method delegating into getByID (N2571) -- it is
a different method, not a twin.

The block-only fallback NEVER applies here: the
callee remaps the name through
SaveVersion.modContentNameMap only when the type
is block (ContentLoader.java:235-237) -- here
the type is always unitCommand, so "water" stays
"water" and resolves through the unitCommand
map, never remapped to "shallow-water". The
proof pins that with real command names ("move",
"repair", "mine", "assist" from
UnitCommand.loadAll, ai/UnitCommand.java) and
that a legacy name absent from the command map
returns null.

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493
precedent), placed after
source_content_loader_unit_command_int_state
(N2571) as the LAST ContentLoader state function
in the file by Java order (388 < 392; the class
ends at ContentLoader.java:395). One slice
source for the method itself
(ContentLoader.java); the fallback table is
declared in SaveFileReader.java, cited as the
java_source of the fallback_map input. The other
three N2597 methods (block, unit, unitStance)
have their own register scripts and merge into
the SAME N2597 ledger entry (combined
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
PROOF = '/root/C08ContentLoaderUnitCommandStringProof'
UNIT_COMMAND_STRING_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_unit_command_string_state'
TESTS = ['test_c08_content_loader_unit_command_string_registration', 'test_all_c08_content_loader_unit_command_string_input_evidence_is_exact', 'test_content_loader_unit_command_string_state', 'test_reference_graph_and_actual_c08_content_loader_unit_command_string']
# The slice source the N2597 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public UnitCommand unitCommand(String name){',
    '        return getByName(ContentType.unitCommand, name);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.unitCommand(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure delegate into N2554 (ContentLoader.java:393): `return getByName(ContentType.unitCommand, name);` -- NO logic is copied into this slice. The null-name guard, the null-map guard, the block-only fallback and the map lookup all live in source_content_loader_get_by_name_state (N2554, SourceContentRegistryRuntimeState.gd). If the callee changes, this delegate follows it with no edit of its own.',
    'Type fixed to ContentType.unitCommand, ordinal 16 (ContentLoader.java:393, `getByName(ContentType.unitCommand, name)`; ctype/ContentType.java declares unitCommand=16, the second-to-last declared constant): the GD function passes the literal 16 to the callee, never a type parameter. The proof pins that "move" resolves to the first COMMAND ("move"), not the first unit ("dagger") or the first block ("stone-wall").',
    'Name semantics are inherited whole from the callee N2554 (ContentLoader.java:228-240): name == null returns null before anything else; a null per-type map returns null in its own branch after the name check; a name absent from the per-type map returns null (ObjectMap.get default). This slice adds no branch of its own; the proof drives the delegate through every callee branch.',
    'No block fallback for unitCommand (ContentLoader.java:235-237): the legacy-name fallback `if(type == ContentType.block){ name = SaveVersion.modContentNameMap.get(name, name); }` applies ONLY when type == ContentType.block (ordinal 1) -- here the type is always unitCommand, so the fallback NEVER applies (unlike block(String), where it always applies). A name absent from the fallback table keeps itself (get(name, name) never returns null) and is looked up unchanged. The proof pins that "water" stays "water" and resolves through the unitCommand map, never remapped to "shallow-water".',
    'ContentLoader.unitCommand(String) Windows Godot proof -- debt in GOAL.md section 5: the N2597 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DELEGATE_CALL = '        return getByName(ContentType.unitCommand, name);'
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

    unit_command_string_inputs = {
        'name': a('Variant', '    public UnitCommand unitCommand(String name){', 'The command name to look up (ContentLoader.java:392, the parameter `name` of unitCommand(String), passed through untouched to the callee N2554 as its `name` argument; the callee returns null for a null name before anything else -- the frame takes a Variant so null is representable, like the N2548 version_string input).'),
        'name_map': a('Variant', MAP_LINE, 'The per-type contentNameMap entry for unitCommand (ContentLoader.java:28, `private ObjectMap<String, MappableContent>[] contentNameMap`, indexed by ContentType.ordinal()): a Dictionary name -> content identifier (strings) for unit commands, or null when the per-type map is absent -- the frame model of the per-type ObjectMap, since Java allows a null slot; passed through untouched by this delegate to the callee N2554.'),
        'fallback_map': a('Dictionary', FALLBACK_DECL, 'The legacy-name fallback table (SaveFileReader.java:70, `public static final ObjectMap<String, String> modContentNameMap`, consulted via SaveVersion since SaveVersion extends SaveFileReader): a Dictionary of legacy -> current block names ("water" -> "shallow-water", "craters" -> "crater-stone", "slag" -> "molten-slag"), passed in as a precomputed input and consulted only for ContentType.block -- never for unitCommand, since this delegate fixes the type to ordinal 16.', source=SAVE_FILE_READER),
    }
    unit_command_string_outputs = {
        'content': a('Variant', DELEGATE_CALL, 'The UnitCommand for the name (ContentLoader.java:393, the UnitCommand returned by the delegate call to getByName(ContentType.unitCommand, name); the callee returns the element itself (passthrough) when the name is in the per-type map, or null when the name is null, the per-type map is null, or the name is absent from the map).'),
    }
    return unit_command_string_inputs, unit_command_string_outputs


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
    unit_command_string_inputs, unit_command_string_outputs = definitions()

    entries = [
        ('N2597', UNIT_COMMAND_STRING_OWNER, 'source_content_loader_unit_command_string_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, unit_command_string_inputs, unit_command_string_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.unitCommand(String) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.unitCommand(String) state from ContentLoader.java.'))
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
        godot_owner=_merge_combined(existing.get('godot_owner', ''), UNIT_COMMAND_STRING_OWNER),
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

"""Register Map.toString() (N2595, bundled).

Map.toString() (Map.java:247-253) is the
third of the three bundled methods of N2595
(batch C8-23 BACKUP-E, the Map path trio:
previewFile returns the preview PNG path,
cacheFile the cache data path, toString the
"Map{...}" rendering):
    public String toString(){
        return "Map{" +
        "file='" + file + '\'' +
        ", custom=" + custom +
        ", tags=" + tags +
        '}';
    }
on `public class Map implements
Comparable<Map>, Publishable` (Map.java:20).
`file` is a Fi -- the frame carries its path
String. `custom` is a bool, rendered
"true"/"false" lowercase by Java
String.valueOf(boolean). `tags` is a StringMap
-- the frame carries the PRECOMPUTED
tags_string in arc ObjectMap.toString() format
({k=v, k=v}, hash-table internal order,
verified at arc-core ObjectMap.java:638-640);
GD does NOT reproduce hash order, so the tags
are never joined from a Dictionary here.
Three input symbols, one new result symbol:
to_string.

NOT a twin-register: the decl `public String
toString(){` is shared with 11 slices
(incl. N1784 MappableContent.toString, whose
return is `return name;`), but the
decl+return pair is empty -- the return
`return "Map{" +` is 0-hit in ledger
exact_exprs (main-thread verified). This is
NOT MappableContent.toString() (ctype,
`return name;` -- N1784): a different class,
a different return (decl-share, precedent
N2493/N2583/N2584).

Bundled-slice note: this script registers
ONLY the Map toString. The other two methods
(previewFile, cacheFile) have their own
register scripts and merge into the SAME
N2595 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N1999 precedent); the merge is
idempotent and order preserving, so the
scripts run in Java order and any single run
leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
MAP = 'core/src/mindustry/maps/Map.java'
PROOF = '/root/C08MapToStringProof'
TO_STRING_OWNER = 'SourceMapState.source_map_to_string_state'
TESTS = ['test_c08_map_to_string_registration', 'test_all_c08_map_to_string_input_evidence_is_exact', 'test_map_to_string_state', 'test_reference_graph_and_actual_c08_map_to_string']
# The 1 slice source the N2595 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/Map.java',
]
FORMULA = '        return "Map{" +'
EXACT_EXPRS = [
    '    public String toString(){',
    FORMULA,
    'public class Map implements Comparable<Map>, Publishable{',
]
JAVA_METHOD = 'Map.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Map.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2595 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Map.toString() is CLEAN, verified by the main thread (2026-12-06), no twin-register needed: java_method `Map.toString()` is 0-hit, the return `return "Map{" +` is 0-hit in ledger exact_exprs, and the registry has 0 `map_to_string` symbols before this slice. The shared decl `public String toString(){` (11 slices, incl. N1784 MappableContent.toString with a different return) is decl-share only, not a twin. No GD function renders the Map toString yet.',
    'The other two path methods of the N2595 bundle (previewFile(), cacheFile()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Map toString.',
    'Map.toString() takes the tags as a PRECOMPUTED tags_string in arc ObjectMap.toString() format ({k=v, k=v}, hash-table internal order, ObjectMap.java:638-640) -- GD does NOT reproduce hash order, so never pass a Dictionary and join it in GD.',
    'Java renders the custom bool lowercase ("true"/"false") via String.valueOf(boolean); GD str(true) is "true" and str(false) is "false", and .to_lower() pins the lowercase spelling. Do not render it as 1/0 or True/False.',
]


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
    def a(typ, expr, rule, source=MAP, **extra):
        return backed(typ, source, expr, rule, **extra)

    to_string_inputs = {
        'file_path': a('String', '    public final Fi file;', 'The map base file path (Map.java:26, `public final Fi file;`): the frame carries the Fi path String -- the live Fi is never carried into the frame.'),
        'custom': a('bool', '    public final boolean custom;', 'Whether this is a custom map (Map.java:22, `public final boolean custom;`): the precomputed flag, rendered "true"/"false" lowercase -- a real bool (TYPE_BOOL), not int 1.'),
        'tags_string': a('String', '    public final StringMap tags;', 'The map metadata (Map.java:24, `public final StringMap tags;`): the frame carries the PRECOMPUTED tags_string in arc ObjectMap.toString() format ({k=v, k=v}, hash-table internal order, ObjectMap.java:638-640) -- GD does NOT reproduce hash order.'),
    }
    to_string_outputs = {
        'to_string': a('String', FORMULA, 'The Map rendering (Map.java:247-253, `return "Map{" + ...`): "Map{file=\'<path>\', custom=<true|false>, tags=<tags_string>}" -- a real String (TYPE_STRING).'),
    }
    return to_string_inputs, to_string_outputs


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
    to_string_inputs, to_string_outputs = definitions()

    entries = [
        ('N2595', TO_STRING_OWNER, 'source_map_to_string_state', MAP, 'mindustry.maps.Map', JAVA_METHOD, to_string_inputs, to_string_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Map.toString() state from Map.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Map.toString() state from Map.java.'))
        all_names.extend(names)

    # The N2595 ledger entry is shared by the three bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2595', {})
    source_symbols.upsert_source_slice(GODOT, 'N2595', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), MAP),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Map'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), TO_STRING_OWNER),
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

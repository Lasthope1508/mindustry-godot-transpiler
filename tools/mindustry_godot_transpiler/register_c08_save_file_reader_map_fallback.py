"""Register SaveFileReader.mapFallback(String) (N2561).

SaveFileReader.mapFallback(String)
(SaveFileReader.java:83-85) is one slice (batch
C8-12 SLOT-B): a pure static lookup on the frame
-- the fallback table is a static constant
(SaveFileReader.java:11, `public static final
ObjectMap<String, String> fallback =
ObjectMap.of(...)`) and the method is a single
`return fallback.get(name, name);`. No
SaveFileReader method was ported before this
slice, so this slice is CLEAN -- no
twin-register, no deferred reserves it.

Traps, all pinned by the proof (draft C8-12 §2):
(a) `get(name, name)` -- a name absent from the
table keeps its own name (the default IS the
name), never null, and there is no second
fallback; (b) the table is the legacy
unit-factory / mech-pad table -- NOT
SaveVersion.modContentNameMap (the block renames
"craters" -> "crater-stone", "water" ->
"shallow-water" ... that getByName uses in
N2554); the two tables overlap on a few block
names but are different constants; (c) static --
no instance state, no IOException (unlike every
other SaveFileReader/SaveVersion method, which
is stream IO -- this is the only pure slot of
the io cluster, and the cluster closes after
it); (d) `name == null` is NOT pinned by the
proof -- Java `fallback.get(null, null)` returns
null per ObjectMap semantics, and the limit is
recorded here instead of driving a null through
the GD function.

One GD function on a NEW file
SourceSaveFileReaderState.gd (SaveFileReader had
no GD home yet), the first function of that
file. One slice source: SaveFileReader.java.
This slice closes the io cluster
(SaveFileReader/SaveVersion) for pure slices --
every remaining method of those classes is
stream IO (`throws IOException`) or a static
mutator (SaveVersion.addCustomChunk).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SAVE_FILE_READER = 'core/src/mindustry/io/SaveFileReader.java'
PROOF = '/root/C08SaveFileReaderMapFallbackProof'
MAP_FALLBACK_OWNER = 'SourceSaveFileReaderState.source_save_file_reader_map_fallback_state'
TESTS = ['test_c08_save_file_reader_map_fallback_registration', 'test_all_c08_save_file_reader_map_fallback_input_evidence_is_exact', 'test_save_file_reader_map_fallback_state', 'test_reference_graph_and_actual_c08_save_file_reader_map_fallback']
# The slice source the N2561 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveFileReader.java',
]
EXACT_EXPRS = [
    '    public static String mapFallback(String name){',
    '        return fallback.get(name, name);',
    '    }',
]
JAVA_METHOD = 'SaveFileReader.mapFallback(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Absent name keeps its own name (SaveFileReader.java:84): `return fallback.get(name, name);` -- the default IS the name itself, so a name absent from the table is returned unchanged, never null, and there is no second fallback; pinned by the proof (unknown names and the empty name come back unchanged).',
    'The fallback table is the legacy unit-factory / mech-pad table (SaveFileReader.java:11): `public static final ObjectMap<String, String> fallback = ObjectMap.of(` -- NOT SaveVersion.modContentNameMap (SaveFileReader.java:70, the block renames getByName uses in N2554); the two tables overlap on a few block names ("water" -> "shallow-water") but are different constants, pinned by the proof (legacy factory/pad pairs come from this table).',
    'Static, no IOException (SaveFileReader.java:83): `public static String mapFallback(String name){` -- no instance state and no `throws IOException`, unlike every other SaveFileReader/SaveVersion method, which is stream IO; this is the only pure slot of the io cluster, and the cluster closes after it (draft C8-12 §7.1).',
    'name == null is NOT pinned by the proof (SaveFileReader.java:84): `return fallback.get(name, name);` -- Java `fallback.get(null, null)` returns null per ObjectMap semantics, and the limit is recorded here instead of driving a null through the GD function.',
    'SaveFileReader.mapFallback(String) Windows Godot proof -- debt in GOAL.md section 5: the N2561 proof runs headless on Linux here and waits for a Windows Godot run.',
]

RETURN_COND = '        return fallback.get(name, name);'
FIELD_COND = '    public static final ObjectMap<String, String> fallback = ObjectMap.of('


def definitions():
    def a(typ, expr, rule, source=SAVE_FILE_READER, **extra):
        return backed(typ, source, expr, rule, **extra)

    map_fallback_inputs = {
        'name': a('String', RETURN_COND, 'The legacy content name to map (SaveFileReader.java:84, `fallback.get(name, name)` -- the lookup key; a name absent from the table is returned unchanged, never null).'),
        'fallback': a('Dictionary', FIELD_COND, 'The full fallback table (SaveFileReader.java:11, `public static final ObjectMap<String, String> fallback = ObjectMap.of(...)`, the legacy unit-factory / mech-pad renames, NOT SaveVersion.modContentNameMap); the frame model of the static constant, passed in as a precomputed Dictionary.'),
    }
    map_fallback_outputs = {
        'name': a('String', RETURN_COND, 'The mapped name (SaveFileReader.java:83-85, the whole method: the renamed content name from the fallback table, or the input name itself when absent from the table).'),
    }
    return map_fallback_inputs, map_fallback_outputs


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
    map_fallback_inputs, map_fallback_outputs = definitions()

    entries = [
        ('N2561', MAP_FALLBACK_OWNER, 'source_save_file_reader_map_fallback_state', SAVE_FILE_READER, 'mindustry.io.SaveFileReader', JAVA_METHOD, map_fallback_inputs, map_fallback_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveFileReader.mapFallback(String) state from SaveFileReader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveFileReader.mapFallback(String) state from SaveFileReader.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2561'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2561', dict(status='done', java_source=SAVE_FILE_READER, java_class='mindustry.io.SaveFileReader', java_method=JAVA_METHOD, godot_owner=MAP_FALLBACK_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2561'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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

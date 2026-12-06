"""Register Map.previewFile() (N2595, bundled).

Map.previewFile() (Map.java:74-76) is the
first of the three bundled methods of N2595
(batch C8-23 BACKUP-E, the Map path trio:
previewFile returns the preview PNG path,
cacheFile the cache data path, toString the
"Map{...}" rendering):
    public Fi previewFile(){
        return Vars.mapPreviewDirectory.child((workshop ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");
    }
on `public class Map implements
Comparable<Map>, Publishable` (Map.java:20).
Vars.mapPreviewDirectory is a precomputed
global directory (Vars.java:232, assigned at
Vars.java:339 from
dataDirectory.child("previews/")) -- the
frame carries its path String, never the live
Vars. Fi.child() joins with the platform
separator (arc Fi.java:732, new File(file,
name)); on Linux that is "/". The ternary
picks file.parent().name() for workshop maps
and file.nameWithoutExtension() otherwise --
both are precomputed String inputs, pinned
separately. Four input symbols, one new result
symbol: preview_file.

NOT a twin-register: the body literal is
0-hit in ledger exact_exprs (main-thread
verified). The generic signature line
`public Fi previewFile(){` is not quoted by
any other slice. One slice source for the
method itself: Map.java (the
map_preview_directory input is backed by
Vars.java).

Bundled-slice note: this script registers
ONLY the Map preview file. The other two
methods (cacheFile, toString) have their own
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
VARS = 'core/src/mindustry/Vars.java'
PROOF = '/root/C08MapPreviewFileProof'
PREVIEW_FILE_OWNER = 'SourceMapState.source_map_preview_file_state'
TESTS = ['test_c08_map_preview_file_registration', 'test_all_c08_map_preview_file_input_evidence_is_exact', 'test_map_preview_file_state', 'test_reference_graph_and_actual_c08_map_preview_file']
# The 1 slice source the N2595 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/Map.java',
]
FORMULA = '        return Vars.mapPreviewDirectory.child((workshop ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");'
EXACT_EXPRS = [
    '    public Fi previewFile(){',
    FORMULA,
    'public class Map implements Comparable<Map>, Publishable{',
]
JAVA_METHOD = 'Map.previewFile()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Map.previewFile() Windows Godot proof -- debt in GOAL.md section 5: the N2595 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Map.previewFile() is CLEAN, verified by the main thread (2026-12-06), no twin-register needed: java_method `Map.previewFile()` is 0-hit, the body literal is 0-hit in ledger exact_exprs, and the registry has 0 `map_preview_file` symbols before this slice. No GD function computes the Map preview file yet.',
    'The other two path methods of the N2595 bundle (cacheFile(), toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Map preview file.',
    'Map.previewFile() joins the precomputed preview-directory path with "/" (arc Fi.child, Fi.java:732, new File(file, name) -- "/" on Linux); the Java File constructor strips a trailing separator, so the frame directory never ends with "/". Do not re-derive the directory from Vars at runtime.',
    'Map.createSteamPreview() (Map.java:214-217) is a DIFFERENT live Steam method with an exists()/extEquals guard on the parent -- it is not ported here and its body is not quoted by this slice.',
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

    preview_file_inputs = {
        'map_preview_directory': a('String', '    public static Fi mapPreviewDirectory;', 'The precomputed preview directory path (Vars.java:232, `public static Fi mapPreviewDirectory;`, assigned at Vars.java:339 from dataDirectory.child("previews/")): the frame carries its path String -- the live Vars is never carried into the frame.', source=VARS),
        'workshop': a('bool', '    public boolean workshop;', 'Whether this map is managed, e.g. downloaded from the Steam workshop (Map.java:30, `public boolean workshop;`): the precomputed flag that selects the parent-name branch -- a real bool (TYPE_BOOL), not int 1.'),
        'file_parent_name': a('String', 'file.parent().name()', 'The parent directory name of the map file (Map.java:75, `file.parent().name()` in the workshop branch of the previewFile ternary): a precomputed String -- the live Fi is never carried into the frame.'),
        'file_name_without_extension': a('String', 'file.nameWithoutExtension()', 'The map file name without parent paths or extension (Map.java:75, `file.nameWithoutExtension()` in the non-workshop branch; arc Fi.java:172-177, substring before the last dot): a precomputed String.'),
    }
    preview_file_outputs = {
        'preview_file': a('String', FORMULA, 'The preview PNG path (Map.java:74-76): the precomputed preview directory joined with "/" to the branch name plus "_v2.png" -- a real String (TYPE_STRING).'),
    }
    return preview_file_inputs, preview_file_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    upstream[VARS] = (ROOT / 'mindustry-upstream' / VARS).read_text(encoding='utf-8')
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
    preview_file_inputs, preview_file_outputs = definitions()

    entries = [
        ('N2595', PREVIEW_FILE_OWNER, 'source_map_preview_file_state', MAP, 'mindustry.maps.Map', JAVA_METHOD, preview_file_inputs, preview_file_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Map.previewFile() state from Map.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Map.previewFile() state from Map.java.'))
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
        godot_owner=_merge_combined(existing.get('godot_owner', ''), PREVIEW_FILE_OWNER),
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

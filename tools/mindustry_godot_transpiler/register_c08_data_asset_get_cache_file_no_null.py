"""DataAsset.getCacheFileNoNull() (N2671, bundled).

DataAsset.getCacheFileNoNull() (DataAsset.java:61-65) calls getCacheFile() and throws RuntimeException when it is null. GD calls this slice own getCacheFile function; the throw is modeled as the error envelope (the N2654 precedent): success carries only cache_file, failure carries cache_file null plus the exact Java message.

NOT a twin-register: java_method `DataAsset.getCacheFileNoNull()` is 0-hit in the ledger and every
distinctive body line is 0-hit in ledger exact_exprs (main-thread
FREE-check plus body-literal check at HEAD 55fda52c); shared decl or
class lines are decl-share, not a body twin. One slice source for the
method itself: core/src/mindustry/mod/data/DataAsset.java (canonical-only bundle -- no /type/ java_source,
no mirror contract).

Bundled-slice note: this script registers ONLY DataAsset.getCacheFileNoNull(). The other eight
methods of N2671 have their own register scripts and merge into the
SAME N2671 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts run in draft order.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/data/DataAsset.java'
PROOF = '/root/C08DataAssetGetCacheFileNoNullProof'
OWNER = 'SourceDataAssetState.source_data_asset_get_cache_file_no_null_state'
TESTS = ['test_c08_data_asset_get_cache_file_no_null_registration', 'test_all_c08_data_asset_get_cache_file_no_null_input_evidence_is_exact', 'test_data_asset_get_cache_file_no_null_state', 'test_reference_graph_and_actual_c08_data_asset_get_cache_file_no_null']
SLICE_SOURCES = ['core/src/mindustry/mod/data/DataAsset.java', 'core/src/mindustry/mod/DataAssetCache.java']
EXACT_EXPRS = ['    public Fi getCacheFileNoNull(){', '        Fi file = getCacheFile();', '        if(file == null) throw new RuntimeException("Cache file for asset " + path + " not found!");', '        return file;']
JAVA_METHOD = 'DataAsset.getCacheFileNoNull()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataAsset.getCacheFileNoNull() Windows Godot proof -- debt in GOAL.md section 5: the N2671 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataAsset.getCacheFileNoNull() is CLEAN, verified at HEAD 55fda52c: java_method `DataAsset.getCacheFileNoNull()` is 0-hit in the ledger, every distinctive body line is 0-hit in ledger exact_exprs, and the registry has 0 `source_data_asset_get_cache_file_no_null` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-A1): DataAsset.getCacheFileNoNull() (DataAsset.java:61-65) calls getCacheFile() and throws RuntimeException when it is null. GD calls this slice own getCacheFile function; the throw is modeled as the error envelope (the N2654 precedent): success carries only cache_file, failure carries cache_file null plus the exact Java message.', 'The other eight methods of the N2671 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY DataAsset.getCacheFileNoNull().', 'Canonical-only bundle: no /type/ java_source among the nine methods, so no mirror contract is created for N2671.']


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
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'override_cache_file': a('Variant', '    private @Nullable Fi overrideCacheFile;', 'The override cache file descriptor (DataAsset.java:15), null when unset; a path String in the frame.'),
        'string_hash': a('Variant', '    public @Nullable String stringHash;', 'The asset string hash (DataAsset.java:24), null when unset.'),
        'file_by_hash': a('Dictionary', '    private ObjectMap<String, Fi> hashToFile = new ObjectMap<>();', 'The precomputed DataAssetCache hashToFile map (DataAssetCache.java:13): hash String -> file path String.', source='core/src/mindustry/mod/DataAssetCache.java'),
        'path': a('String', '    public String path = "";', 'The asset path (DataAsset.java:18), interpolated into the RuntimeException message.'),
    }
    method_outputs = {
        'cache_file': a('Variant', '        return file;', 'The non-null cache file (DataAsset.java:64); null in the error envelope when getCacheFile() returned null.'),
        'error': a('String', '        if(file == null) throw new RuntimeException("Cache file for asset " + path + " not found!");', 'The Java RuntimeException message (DataAsset.java:63), present only in the error envelope (the N2654 error-envelope precedent).'),
    }
    return method_inputs, method_outputs


def verify():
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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2671', OWNER, 'source_data_asset_get_cache_file_no_null', JAVA_FILE, 'mindustry.mod.data.DataAsset', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataAsset.getCacheFileNoNull() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataAsset.getCacheFileNoNull() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2671', {})
    source_symbols.upsert_source_slice(GODOT, 'N2671', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.data.DataAsset'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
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

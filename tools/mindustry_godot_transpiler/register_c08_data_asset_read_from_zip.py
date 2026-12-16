"""DataAsset.readFromZip(String, Fi) register (N2808, bundled).

DataAsset.readFromZip(String, Fi) (core/src/mindustry/mod/data/DataAsset.java) is one of the six bundled methods of N2808 (batch C8-66, research C8-39 SLOT-B14, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16 (file/stream-descriptor precedent N2790/N2791/N2797): descriptor ops in exact Java order; file/stream results and errors arrive precomputed, GD decides assignment order, early returns and error envelopes, calling already-ported siblings itself.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs; shared generic lines (the readFromZip/readOverride decl lines owned by N2790 PatchAsset overrides, the generic read/write decl lines owned by N2740, updateData(data) owned by N2723, Fi file = getCacheFile() owned by N2671/N2790, int len/byte[]/writeInt/write lines owned by N2790) are not re-extracted. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/data/DataAsset.java.

Bundled-slice note: this script registers ONLY DataAsset.readFromZip(String, Fi). The other five methods of N2808 have their own register scripts and merge into the SAME N2808 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/data/DataAsset.java'
PROOF = '/root/C08DataAssetReadFromZipProof'
OWNER = 'SourceDataAssetState.source_data_asset_read_from_zip_state'
TESTS = ['test_c08_data_asset_read_from_zip_registration', 'test_all_c08_data_asset_read_from_zip_input_evidence_is_exact', 'test_data_asset_read_from_zip_state', 'test_reference_graph_and_actual_c08_data_asset_read_from_zip']
SLICE_SOURCES = ['core/src/mindustry/mod/data/DataAsset.java']
EXACT_EXPRS = ['        if(isAlwaysEmbedded()) throw new UnsupportedOperationException("Always-embedded assets need custom implementations for reading.");', '        updateData(file.readBytes());']
JAVA_METHOD = 'DataAsset.readFromZip(String, Fi)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataAsset.readFromZip(String, Fi) Windows Godot proof -- debt in GOAL.md section 5: the N2808 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataAsset.readFromZip(String, Fi) is CLEAN, verified at HEAD 74518c0b: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs; shared generic lines owned by N2790/N2740/N2723/N2671 are not re-extracted. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16 (file/stream-descriptor precedent N2790/N2791/N2797): descriptor ops in exact Java order; file/stream results and errors arrive precomputed, GD decides assignment order, early returns and error envelopes.', 'The other methods of the N2808 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY DataAsset.readFromZip(String, Fi).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2808.']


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
        'path': a('String', '        updateData(file.readBytes());', 'Zip entry path handed to setPath.'),
        'file': a('Variant', '        updateData(file.readBytes());', 'Zip file descriptor.'),
        'file_bytes': a('Array', '        updateData(file.readBytes());', 'file.readBytes result, precomputed.'),
        'type_embedded': a('bool', '        if(isAlwaysEmbedded()) throw new UnsupportedOperationException("Always-embedded assets need custom implementations for reading.");', 'isAlwaysEmbedded flag of the asset type.'),
        'old_path': a('String', '        if(isAlwaysEmbedded()) throw new UnsupportedOperationException("Always-embedded assets need custom implementations for reading.");', 'Previous path, kept when the embedded guard throws before setPath.'),
        'old_name': a('String', '        if(isAlwaysEmbedded()) throw new UnsupportedOperationException("Always-embedded assets need custom implementations for reading.");', 'Previous name, kept when the embedded guard throws.'),
        'hash_to_file': a('Dictionary', '        updateData(file.readBytes());', 'Asset cache hash map for the updateData delegate.'),
        'cache_directory': a('String', '        updateData(file.readBytes());', 'Cache directory for the updateData delegate.'),
        'existing_file_length': a('int', '        updateData(file.readBytes());', 'Existing cache file length for the updateData delegate.'),
        'error': a('Variant', '        updateData(file.readBytes());', 'Error descriptor from readBytes, or null.'),
    }
    method_outputs = {
        'path': a('String', '        updateData(file.readBytes());', 'Normalized path, or old path on embedded throw.'),
        'name': a('String', '        updateData(file.readBytes());', 'Asset name, or old name on embedded throw.'),
        'byte_hash': a('Variant', '        updateData(file.readBytes());', 'Hash bytes from updateData, or null.'),
        'string_hash': a('Variant', '        updateData(file.readBytes());', 'Encoded hash from updateData, or null.'),
        'hash_to_file': a('Dictionary', '        updateData(file.readBytes());', 'Updated cache hash map.'),
        'wrote': a('bool', '        updateData(file.readBytes());', 'Whether the cache file write happens.'),
        'ops': a('Array', '        updateData(file.readBytes());', 'Ordered descriptor ops.'),
        'error': a('Variant', '        if(isAlwaysEmbedded()) throw new UnsupportedOperationException("Always-embedded assets need custom implementations for reading.");', 'Embedded-guard throw, readBytes error, or null.'),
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
        ('N2808', OWNER, 'source_data_asset_read_from_zip_state', JAVA_FILE, 'mindustry.mod.data.DataAsset', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataAsset.readFromZip(String, Fi) state from DataAsset.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataAsset.readFromZip(String, Fi) state from DataAsset.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2808', {})
    source_symbols.upsert_source_slice(GODOT, 'N2808', dict(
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

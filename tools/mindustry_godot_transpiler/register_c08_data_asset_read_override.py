"""DataAsset.readOverride(String, Fi) register (N2808, bundled).

DataAsset.readOverride(String, Fi) (core/src/mindustry/mod/data/DataAsset.java) is one of the six bundled methods of N2808 (batch C8-66, research C8-39 SLOT-B14, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16 (file/stream-descriptor precedent N2790/N2791/N2797): descriptor ops in exact Java order; file/stream results and errors arrive precomputed, GD decides assignment order, early returns and error envelopes, calling already-ported siblings itself.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs; shared generic lines (the readFromZip/readOverride decl lines owned by N2790 PatchAsset overrides, the generic read/write decl lines owned by N2740, updateData(data) owned by N2723, Fi file = getCacheFile() owned by N2671/N2790, int len/byte[]/writeInt/write lines owned by N2790) are not re-extracted. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/data/DataAsset.java.

Bundled-slice note: this script registers ONLY DataAsset.readOverride(String, Fi). The other five methods of N2808 have their own register scripts and merge into the SAME N2808 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/data/DataAsset.java'
PROOF = '/root/C08DataAssetReadOverrideProof'
OWNER = 'SourceDataAssetState.source_data_asset_read_override_state'
TESTS = ['test_c08_data_asset_read_override_registration', 'test_all_c08_data_asset_read_override_input_evidence_is_exact', 'test_data_asset_read_override_state', 'test_reference_graph_and_actual_c08_data_asset_read_override']
SLICE_SOURCES = ['core/src/mindustry/mod/data/DataAsset.java']
EXACT_EXPRS = ['        setHash(file.sha256());', '        this.overrideCacheFile = file;', '        assetCache.addOverride(stringHash, file);']
JAVA_METHOD = 'DataAsset.readOverride(String, Fi)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataAsset.readOverride(String, Fi) Windows Godot proof -- debt in GOAL.md section 5: the N2808 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataAsset.readOverride(String, Fi) is CLEAN, verified at HEAD 74518c0b: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs; shared generic lines owned by N2790/N2740/N2723/N2671 are not re-extracted. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16 (file/stream-descriptor precedent N2790/N2791/N2797): descriptor ops in exact Java order; file/stream results and errors arrive precomputed, GD decides assignment order, early returns and error envelopes.', 'The other methods of the N2808 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY DataAsset.readOverride(String, Fi).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2808.']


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
        'path': a('String', '        setHash(file.sha256());', 'Disk path handed to setPath.'),
        'file': a('Variant', '        this.overrideCacheFile = file;', 'Override file descriptor.'),
        'file_hash': a('Array', '        setHash(file.sha256());', 'file.sha256 result, precomputed.'),
        'hash_to_file': a('Dictionary', '        assetCache.addOverride(stringHash, file);', 'Asset cache hash map for addOverride.'),
        'error': a('Variant', '        setHash(file.sha256());', 'Error descriptor from sha256, or null.'),
    }
    method_outputs = {
        'path': a('String', '        setHash(file.sha256());', 'Normalized path from the setPath sibling.'),
        'name': a('String', '        setHash(file.sha256());', 'Asset name from the setPath sibling.'),
        'byte_hash': a('Variant', '        setHash(file.sha256());', 'Hash bytes from setHash, or null.'),
        'string_hash': a('Variant', '        setHash(file.sha256());', 'Encoded hash from setHash, or null.'),
        'override_cache_file': a('Variant', '        this.overrideCacheFile = file;', 'The override file, or null before assignment.'),
        'hash_to_file': a('Dictionary', '        assetCache.addOverride(stringHash, file);', 'Cache hash map after addOverride.'),
        'ops': a('Array', '        assetCache.addOverride(stringHash, file);', 'Ordered descriptor ops.'),
        'error': a('Variant', '        setHash(file.sha256());', 'sha256/setHash error, or null.'),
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
        ('N2808', OWNER, 'source_data_asset_read_override_state', JAVA_FILE, 'mindustry.mod.data.DataAsset', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataAsset.readOverride(String, Fi) state from DataAsset.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataAsset.readOverride(String, Fi) state from DataAsset.java.'))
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

"""Register DataAsset.setHash(byte[]) (N2679, bundled).

DataAsset.setHash(byte[]) (DataAsset.java:31-35) is one of the six bundled
methods of N2679 (batch C8-40, C8-32 SLOT-B9, Tier B, CANONICAL-ONLY):
    public void setHash(byte[] value){
        if(value.length != 32) throw new IllegalArgumentException("hash must be 32 bytes long: " + value.length);
        byteHash = value;
        stringHash = DataAssetCache.encodeHash(value);
    }
on `public abstract class DataAsset implements Comparable<DataAsset>{`
(DataAsset.java). Frame (draft C8-32 SLOT-B9): value is the precomputed byte array as an Array of ints (0-255), the N2664 encodeHash frame shape. GD validates the length itself and calls the already-ported N2664 DataAssetCache.encodeHash GD function directly (call-line only, not re-registered). The Java IllegalArgumentException is the error envelope (the N2654/N2671 precedent): failure carries byte_hash and string_hash null plus the exact Java message; success carries only byte_hash and string_hash. byteHash is assigned by reference in Java, so GD returns the input Array as-is. The live DataAsset is never carried into the frame.

NOT a twin-register: java_method `DataAsset.setHash(byte[])` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_data_asset_set_hash_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/mod/data/DataAsset.java.

Bundled-slice note: this script registers ONLY DataAsset.setHash(byte[]). The other
five methods of N2679 (Maps.getNextMap(Gamemode, Map), NetServer.isWaitingForPlayers(), Mods.orderedMods(), DataAsset.setPath(String), Renderer.clampScale()) have their own register scripts
and merge into the SAME N2679 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/data/DataAsset.java'
PROOF = '/root/C08DataAssetSetHashProof'
OWNER = 'SourceDataAssetState.source_data_asset_set_hash_state'
TESTS = ['test_c08_data_asset_set_hash_registration', 'test_all_c08_data_asset_set_hash_input_evidence_is_exact', 'test_data_asset_set_hash_state', 'test_reference_graph_and_actual_c08_data_asset_set_hash']
SLICE_SOURCES = ['core/src/mindustry/mod/data/DataAsset.java']
EXACT_EXPRS = ['    public void setHash(byte[] value){', '        if(value.length != 32) throw new IllegalArgumentException("hash must be 32 bytes long: " + value.length);', '        byteHash = value;', '        stringHash = DataAssetCache.encodeHash(value);', 'public abstract class DataAsset implements Comparable<DataAsset>{']
JAVA_METHOD = 'DataAsset.setHash(byte[])'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataAsset.setHash(byte[]) Windows Godot proof -- debt in GOAL.md section 5: the N2679 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataAsset.setHash(byte[]) is CLEAN, verified at HEAD 6ead9a88: java_method `DataAsset.setHash(byte[])` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_data_asset_set_hash_state` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B9): value is the precomputed byte array as an Array of ints (0-255), the N2664 encodeHash frame shape. GD validates the length itself and calls the already-ported N2664 DataAssetCache.encodeHash GD function directly (call-line only, not re-registered). The Java IllegalArgumentException is the error envelope (the N2654/N2671 precedent): failure carries byte_hash and string_hash null plus the exact Java message; success carries only byte_hash and string_hash. byteHash is assigned by reference in Java, so GD returns the input Array as-is. The live DataAsset is never carried into the frame.', 'DataAsset.setHash validates BEFORE assigning -- a wrong-length value leaves both fields untouched (null in the error envelope); its message differs from encodeHash own message, and the proof pins the exact setHash wording.', 'The other five methods of the N2679 bundle (Maps.getNextMap(Gamemode, Map), NetServer.isWaitingForPlayers(), Mods.orderedMods(), DataAsset.setPath(String), Renderer.clampScale()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY DataAsset.setHash(byte[]).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2679.']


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
        'value': a('Array', '        if(value.length != 32) throw new IllegalArgumentException("hash must be 32 bytes long: " + value.length);', 'The precomputed byte array (DataAsset.java:31-32) as an Array of ints (0-255), the N2664 encodeHash frame shape.'),
    }
    method_outputs = {
        'byte_hash': a('Variant', '        byteHash = value;', 'The byteHash field after the call (DataAsset.java:33): the input Array as-is on success, null in the error envelope.'),
        'string_hash': a('Variant', '        stringHash = DataAssetCache.encodeHash(value);', 'The stringHash field after the call (DataAsset.java:34): the N2664 encodeHash result on success, null in the error envelope.'),
        'error': a('String', '        if(value.length != 32) throw new IllegalArgumentException("hash must be 32 bytes long: " + value.length);', 'The Java IllegalArgumentException message (DataAsset.java:32), present only in the error envelope (the N2654 error-envelope precedent).'),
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
        ('N2679', OWNER, 'source_data_asset_set_hash', JAVA_FILE, 'mindustry.mod.data.DataAsset', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataAsset.setHash(byte[]) state from DataAsset.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataAsset.setHash(byte[]) state from DataAsset.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2679', {})
    source_symbols.upsert_source_slice(GODOT, 'N2679', dict(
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

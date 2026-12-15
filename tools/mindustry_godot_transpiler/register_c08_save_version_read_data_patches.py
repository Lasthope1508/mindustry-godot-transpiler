"""SaveVersion.readDataPatches(DataInput) (N2791, bundled).

SaveVersion.readDataPatches(DataInput) is one of the two methods of N2791
(research C8-38 SLOT-C1, Tier C, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN conditional stream-descriptor frame khi cấp số 2026-12-15 (tiền lệ B1-B4/B7 N2778-N2781/N2784; không byte-cursor F1) -- recorded here and in deferred.

Frame: patch list stream descriptor: read_int version (ignored), read_int total (negative throws NegativeArraySize from Seq capacity), per entry read_byte type id validated against DataAssetType.all size 6 (invalid throws IOException with the exact message, assets so far kept), read_utf path, read_boolean embedded, create + set_path, embedded asset_read else read_fully 32-byte hash + set_hash + log_warn when not cached; fire DataPatchLoadEvent then state.data.load. Save11/Save12 override readDataPatches are different methods, not this slot.

GD home: stem convention -- both in
SourceSaveIOState.gd in Java order (readDataPatches
519/writeDataPatches 557 after readEntities 513 of
N2779, before save_preview_loader_load_async).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 8512552d (2026-12-15) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix and
shorthand forms too), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_save_version_read_data_patches_state`
symbols, planned files absent, and the GD symbol
0-hit before this slice.

Bundled-slice note: this script registers ONLY
SaveVersion.readDataPatches(DataInput). The other
method of the bundle has its own register script
and merges into the SAME N2791 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveVersion.java'
PROOF = '/root/C08SaveVersionReadDataPatchesProof'
OWNER = 'SourceSaveIOState.source_save_version_read_data_patches_state'
TESTS = ['test_c08_save_version_read_data_patches_registration', 'test_all_c08_save_version_read_data_patches_input_evidence_is_exact', 'test_save_version_read_data_patches_state', 'test_reference_graph_and_actual_c08_save_version_read_data_patches']
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveVersion.java',
]
EXACT_EXPRS = ['    public void readDataPatches(DataInput stream) throws IOException{', '        stream.readInt(); //version - ignored for now', '        int total = stream.readInt();', '        Seq<DataAsset> assets = new Seq<>(total);', '        for(int i = 0; i < total; i++){', '            byte typeId = stream.readByte();', '            if(typeId < 0 || typeId >= DataAssetType.all.length) throw new IOException("Invalid asset type ID: " + typeId);', '            String path = stream.readUTF();', '            boolean embedded = stream.readBoolean();', '            var type = DataAssetType.all[typeId];', '            var asset = type.create();', '            asset.setPath(path);', '            if(embedded){', '                asset.read(stream);', '                byte[] hash = new byte[32];', '                stream.readFully(hash);', '                asset.setHash(hash);', '                if(!asset.isCached()){', '                    Log.warn("Asset @: cache file not found.", asset.path);', '            assets.add(asset);', '        Events.fire(new DataPatchLoadEvent(assets));', '        state.data.load(assets);']
JAVA_METHOD = 'SaveVersion.readDataPatches(DataInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 7 entries.
DEFERRED = ['SaveVersion.readDataPatches(DataInput) Windows Godot proof -- debt in GOAL.md section 5: the N2791 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveVersion.readDataPatches(DataInput) is CLEAN, verified FREE-check 6 steps at HEAD 8512552d (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, prefix/shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_save_version_read_data_patches_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: patch list stream descriptor, forceEmbed branch is on the write side; read side keeps version-ignored, invalid type id throw, hash/cache warn branch in Java order. MAIN THREAD XÁC NHẬN conditional stream-descriptor frame khi cấp số 2026-12-15 (tiền lệ B1-B4/B7 N2778-N2781/N2784; không byte-cursor F1) -- recorded here and in deferred. (research C8-38 SLOT-C1)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other method of the N2791 bundle (SaveVersion.readDataPatches(DataInput), SaveVersion.writeDataPatches(DataOutput, boolean)) has its own register script and merges into the SAME N2791 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- both in SourceSaveIOState.gd in Java order readDataPatches 519/writeDataPatches 557 (after readEntities 513 of N2779, before save_preview_loader_load_async). Canonical-only: io/ has no /type/, no mirror.', 'Save11.readDataPatches(DataInput) and Save12.readDataPatches(DataInput) overrides are separate methods in io/versions/, not part of N2791; they stay unslotted here.']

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
        'version': a('int', '        stream.readInt(); //version - ignored for now', 'Patch format version read_int descriptor value; ignored after reading.'),
        'total': a('int', '        int total = stream.readInt();', 'Asset count read_int descriptor value; negative throws NegativeArraySize from Seq capacity.'),
        'entries': a('Array', '            byte typeId = stream.readByte();', 'Per-asset stream descriptor entries: type_id/path/embedded/hash/is_cached/asset token in visited order.'),
    }
    method_outputs = {
        'ops': a('Array', '        Events.fire(new DataPatchLoadEvent(assets));', 'Stream descriptor ops in Java order, truncated at a throw.'),
        'assets': a('Array', '            assets.add(asset);', 'Asset tokens added so far, visited order.'),
        'count': a('int', '        int total = stream.readInt();', 'Number of assets added.'),
        'error': a('String', '            if(typeId < 0 || typeId >= DataAssetType.all.length) throw new IOException("Invalid asset type ID: " + typeId);', 'Exact throw message, empty on success.'),
        'thrown': a('bool', '            if(typeId < 0 || typeId >= DataAssetType.all.length) throw new IOException("Invalid asset type ID: " + typeId);', 'Whether the read threw.'),
        'completed': a('bool', '        state.data.load(assets);', 'Whether fire + data load ran.'),
    }
    return method_inputs, method_outputs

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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2791', OWNER, 'source_save_version_read_data_patches_state', JAVA_FILE, 'mindustry.io.SaveVersion', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveVersion.readDataPatches(DataInput) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveVersion.readDataPatches(DataInput) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2791', {})
    source_symbols.upsert_source_slice(GODOT, 'N2791', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.SaveVersion'),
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

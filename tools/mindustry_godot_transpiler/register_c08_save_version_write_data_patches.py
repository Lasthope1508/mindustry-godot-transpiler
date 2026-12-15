"""SaveVersion.writeDataPatches(DataOutput, boolean) (N2791, bundled).

SaveVersion.writeDataPatches(DataOutput, boolean) is one of the two methods of N2791
(research C8-38 SLOT-C1, Tier C, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN conditional stream-descriptor frame khi cấp số 2026-12-15 (tiền lệ B1-B4/B7 N2778-N2781/N2784; không byte-cursor F1) -- recorded here and in deferred.

Frame: patch list stream descriptor: write_int DataPatcher.patchFormatVersion (2), write_int asset count, per asset embed = forceEmbed || isAlwaysEmbedded() || byteHash == null (forceEmbed branch verbatim), write_byte type ordinal, write_utf path, write_boolean embed, then asset.write(stream) or write(byteHash) in Java order.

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
`source_save_version_write_data_patches_state`
symbols, planned files absent, and the GD symbol
0-hit before this slice.

Bundled-slice note: this script registers ONLY
SaveVersion.writeDataPatches(DataOutput, boolean).
The other method of the bundle has its own
register script and merges into the SAME N2791
ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveVersion.java'
PROOF = '/root/C08SaveVersionWriteDataPatchesProof'
OWNER = 'SourceSaveIOState.source_save_version_write_data_patches_state'
TESTS = ['test_c08_save_version_write_data_patches_registration', 'test_all_c08_save_version_write_data_patches_input_evidence_is_exact', 'test_save_version_write_data_patches_state', 'test_reference_graph_and_actual_c08_save_version_write_data_patches']
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveVersion.java',
]
EXACT_EXPRS = ['    public void writeDataPatches(DataOutput stream, boolean forceEmbed) throws IOException{', '        stream.writeInt(DataPatcher.patchFormatVersion);', '        var assets = state.data.getAllAssets();', '        stream.writeInt(assets.size);', '        for(var asset : assets){', '            boolean embed = forceEmbed || asset.isAlwaysEmbedded() || asset.byteHash == null;', '            stream.writeByte(asset.getType().ordinal());', '            stream.writeUTF(asset.path);', '            stream.writeBoolean(embed);', '            if(embed){', '                asset.write(stream);', '                stream.write(asset.byteHash);']
JAVA_METHOD = 'SaveVersion.writeDataPatches(DataOutput, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['SaveVersion.writeDataPatches(DataOutput, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2791 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveVersion.writeDataPatches(DataOutput, boolean) is CLEAN, verified FREE-check 6 steps at HEAD 8512552d (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, prefix/shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_save_version_write_data_patches_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: patch list stream descriptor, forceEmbed branch verbatim (forceEmbed || isAlwaysEmbedded() || byteHash == null), stream ops in Java order. MAIN THREAD XÁC NHẬN conditional stream-descriptor frame khi cấp số 2026-12-15 (tiền lệ B1-B4/B7 N2778-N2781/N2784; không byte-cursor F1) -- recorded here and in deferred. (research C8-38 SLOT-C1)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other method of the N2791 bundle (SaveVersion.readDataPatches(DataInput), SaveVersion.writeDataPatches(DataOutput, boolean)) has its own register script and merges into the SAME N2791 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- both in SourceSaveIOState.gd in Java order readDataPatches 519/writeDataPatches 557 (after readEntities 513 of N2779, before save_preview_loader_load_async). Canonical-only: io/ has no /type/, no mirror.']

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
        'force_embed': a('bool', '            boolean embed = forceEmbed || asset.isAlwaysEmbedded() || asset.byteHash == null;', 'forceEmbed flag; short-circuits the embed decision per asset.'),
        'assets': a('Array', '        var assets = state.data.getAllAssets();', 'Asset descriptors from getAllAssets: type_ordinal/path/always_embedded/byte_hash/asset token in visited order.'),
    }
    method_outputs = {
        'ops': a('Array', '        stream.writeInt(DataPatcher.patchFormatVersion);', 'Stream descriptor ops in Java order.'),
        'count': a('int', '        stream.writeInt(assets.size);', 'Asset count written.'),
        'embed_flags': a('Array', '            boolean embed = forceEmbed || asset.isAlwaysEmbedded() || asset.byteHash == null;', 'Per-asset embed decision in visited order.'),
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
        ('N2791', OWNER, 'source_save_version_write_data_patches_state', JAVA_FILE, 'mindustry.io.SaveVersion', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveVersion.writeDataPatches(DataOutput, boolean) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveVersion.writeDataPatches(DataOutput, boolean) state.'))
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

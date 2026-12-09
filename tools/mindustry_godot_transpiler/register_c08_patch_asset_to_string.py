"""PatchAsset.toString() (N2640, bundled).

PatchAsset.toString() (core/src/mindustry/mod/data/PatchAsset.java) is one of the seven
bundled methods of N2640 (batch C8-32,
C8-29 SLOT-A22, Tier A, the
mixed singles x7 bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2640 ports SectorInfo.sectorDataMatches(Sector), SectorInfo.hasExport(Item), SectorInfo.getImportRates(Planet), ContentAsset.getFullPath(), Schematic.Stile.copy(), SectorInfo.ExportStat.toString(), PatchAsset.toString())):
    public String toString(){
        return !json.isObject() ? patch : json.prettyPrint(OutputType.minimal, 2);

Bundled-slice note: this script registers ONLY
the PatchAsset.toString(). The other six methods have
their own register scripts and merge into the
SAME N2640 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/data/PatchAsset.java'
PROOF = '/root/C08PatchAssetToStringProof'
OWNER = 'SourceDataAssetState.source_patch_asset_to_string_state'
TESTS = ['test_c08_patch_asset_to_string_registration', 'test_all_c08_patch_asset_to_string_input_evidence_is_exact', 'test_patch_asset_to_string_state', 'test_reference_graph_and_actual_c08_patch_asset_to_string']
# The slice sources the N2640 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/data/PatchAsset.java',
]
EXACT_EXPRS = ['    public String toString(){', '        return !json.isObject() ? patch : json.prettyPrint(OutputType.minimal, 2);', 'public class PatchAsset extends DataAsset{']
JAVA_METHOD = 'PatchAsset.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['PatchAsset.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2640 proof runs headless on Linux here and waits for a Windows Godot run.', 'PatchAsset.toString() is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `PatchAsset.toString()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_patch_asset_to_string_state` symbols before this slice. No GD function computes this yet.', 'The other six N2640 methods (SectorInfo.sectorDataMatches(Sector), SectorInfo.hasExport(Item), SectorInfo.getImportRates(Planet), ContentAsset.getFullPath(), Schematic.Stile.copy(), SectorInfo.ExportStat.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the PatchAsset.toString().', "The bare decl line `    public String toString(){` is shared with other toString decls (N2492/N2584/N2595/N2601/N2607/N2608/N2621/N2627/N2634 exact_exprs) -- decl-share only, not a twin: the PatchAsset decl+return pair is 0-hit, and N2621's own comment says the PatchAsset override is NOT in that slice.", 'json.prettyPrint (JsonIO family F2) is precomputed; GD only picks the pretty string when the JSON is an object, else the raw patch.']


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
        'is_object': a('bool', "json.isObject()", "Whether the patch JSON parsed as an object (PatchAsset.java:73)."),
        'patch': a('String', "? patch :", "The raw patch string (PatchAsset.java:73)."),
        'pretty': a('String', "json.prettyPrint(OutputType.minimal, 2)", "The precomputed pretty-printed JSON (PatchAsset.java:73)."),
    }
    method_outputs = {
        'to_string': a('String', "        return !json.isObject() ? patch : json.prettyPrint(OutputType.minimal, 2);", "The patch as a string (PatchAsset.java:71-74)."),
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
        ('N2640', OWNER, 'source_patch_asset_to_string', JAVA_FILE, 'mindustry.mod.data.PatchAsset', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PatchAsset.toString() state from core/src/mindustry/mod/data/PatchAsset.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PatchAsset.toString() state from core/src/mindustry/mod/data/PatchAsset.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2640', {})
    source_symbols.upsert_source_slice(GODOT, 'N2640', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.data.PatchAsset'),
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

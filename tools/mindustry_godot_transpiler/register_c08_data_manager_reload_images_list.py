"""DataManager.reloadImages(Seq<ImageAsset>) register (N2758, bundled).

DataManager.reloadImages(Seq<ImageAsset>) (core/src/mindustry/mod/DataManager.java) is one of the six bundled methods of N2758 (batch C8-56, research C8-37 SLOT-B1, Tier B, CANONICAL-ONLY).
Frame (draft C8-37 SLOT-B1): images param plus the current getImages() list precomputed; GD pins the identity check images != getImages() with is_same -- a different list is copied in via a set op -- then delegates to the reloadImages() sibling of this same slice over the effective list.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw-type forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the class line is decl-share only. Shared generic lines (orderedExternalAssets.clear(); owned by the N2723 rebuildOrderedAssets body, the bare unload() decl shared with DataBundleLoader.unload N2754) are not twins -- the decl+body pair is clean. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/DataManager.java.

Bundled-slice note: this script registers ONLY DataManager.reloadImages(Seq<ImageAsset>). The other five methods of N2758 have their own register scripts and merge into the SAME N2758 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created in the type JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataManager.java'
PROOF = '/root/C08DataManagerReloadImagesListProof'
OWNER = 'SourceDataManagerState.source_data_manager_reload_images_list_state'
TESTS = ['test_c08_data_manager_reload_images_list_registration', 'test_all_c08_data_manager_reload_images_list_input_evidence_is_exact', 'test_data_manager_reload_images_list_state', 'test_reference_graph_and_actual_c08_data_manager_reload_images_list']
SLICE_SOURCES = ['core/src/mindustry/mod/DataManager.java']
EXACT_EXPRS = ['public class DataManager{', '    public void reloadImages(Seq<ImageAsset> images){', '        if(images != getImages()) getImages().set(images);', '', '        reloadImages();', '    }']
JAVA_METHOD = 'DataManager.reloadImages(Seq<ImageAsset>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataManager.reloadImages(Seq<ImageAsset>) Windows Godot proof -- debt in GOAL.md section 5: the N2758 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataManager.reloadImages(Seq<ImageAsset>) is CLEAN, verified at HEAD c60915e2: java_method is 0-hit in the ledger (exact, shorthand and raw-type forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the class line is decl-share only, and shared generic lines (orderedExternalAssets.clear(); from N2723, bare unload() decl from N2754) are not twins. No twin-register needed.', 'Frame (C8-37 SLOT-B1): images param plus the current getImages() list precomputed; GD pins the identity check images != getImages() with is_same -- a different list is copied in via a set op -- then delegates to the reloadImages() sibling of this same slice over the effective list.', 'The other methods of the N2758 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY DataManager.reloadImages(Seq<ImageAsset>).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2758.']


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
        'images': a('Array', '    public void reloadImages(Seq<ImageAsset> images){', 'The images param list.'),
        'current_images': a('Array', '        if(images != getImages()) getImages().set(images);', 'The current getImages() list for the identity check.'),
        'types': a('Array', '        reloadImages();', 'Per-type descriptors {embedded, has_seq, assets} for the rebuildOrderedAssets sibling.'),
    }
    method_outputs = {
        'ops': a('Array', '        reloadImages();', 'Optional set op followed by the reloadImages() sibling ops.'),
        'set_applied': a('bool', '        if(images != getImages()) getImages().set(images);', 'True when images is not the current list and the set ran.'),
        'current_images': a('Array', '        if(images != getImages()) getImages().set(images);', 'The getImages() list after the optional set copy.'),
        'ordered_assets': a('Array', '        reloadImages();', 'Ordered assets from the reloadImages() sibling.'),
        'ordered_external_assets': a('Array', '        reloadImages();', 'Ordered external assets from the reloadImages() sibling.'),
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
        ('N2758', OWNER, 'source_data_manager_reload_images_list_state', JAVA_FILE, 'mindustry.mod.DataManager', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataManager.reloadImages(Seq<ImageAsset>) state from DataManager.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataManager.reloadImages(Seq<ImageAsset>) state from DataManager.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2758', {})
    source_symbols.upsert_source_slice(GODOT, 'N2758', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.DataManager'),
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

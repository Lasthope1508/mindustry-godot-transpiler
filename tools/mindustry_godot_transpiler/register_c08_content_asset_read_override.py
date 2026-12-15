"""ContentAsset.readOverride(String, Fi, ContentType) register (N2790, bundled).

ContentAsset.readOverride(String, Fi, ContentType) (core/src/mindustry/mod/data/ContentAsset.java) is one of the six bundled methods of N2790 (batch C8-62, research C8-38 SLOT-B13, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-15 (stream/file descriptor precedent): cache-file/stream descriptor ops in exact Java order; file/readString/Jval results and errors arrive precomputed, GD decides assignment order, early returns and error envelopes. ContentAsset.compareTo twin via N2621 is not slotted.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs; shared generic lines (try/catch/Log.err/closing braces, and the generic read/write decl lines owned by N2740) are not re-extracted. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/data/ContentAsset.java.

Bundled-slice note: this script registers ONLY ContentAsset.readOverride(String, Fi, ContentType). The other five methods of N2790 have their own register scripts and merge into the SAME N2790 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/data/ContentAsset.java'
PROOF = '/root/C08ContentAssetReadOverrideProof'
OWNER = 'SourceDataAssetState.source_content_asset_read_override_state'
TESTS = ['test_c08_content_asset_read_override_registration', 'test_all_c08_content_asset_read_override_input_evidence_is_exact', 'test_content_asset_read_override_state', 'test_reference_graph_and_actual_c08_content_asset_read_override']
SLICE_SOURCES = ['core/src/mindustry/mod/data/ContentAsset.java']
EXACT_EXPRS = ['public class ContentAsset extends DataAsset{', '    public void readOverride(String path, Fi file, ContentType type) throws IOException{', '        this.type = type;', '        setPath(path);', '        data = file.readString();']
JAVA_METHOD = 'ContentAsset.readOverride(String, Fi, ContentType)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentAsset.readOverride(String, Fi, ContentType) Windows Godot proof -- debt in GOAL.md section 5: the N2790 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentAsset.readOverride(String, Fi, ContentType) is CLEAN, verified at HEAD 522c8f6b: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs; shared generic lines are not re-extracted. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-15 (stream/file descriptor precedent): cache-file/stream descriptor ops in exact Java order; file/readString/Jval results and errors arrive precomputed, GD decides assignment order, early returns and error envelopes. ContentAsset.compareTo twin via N2621 is not slotted.', 'The other methods of the N2790 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ContentAsset.readOverride(String, Fi, ContentType).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2790.']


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
        'path': a('String', '    public void readOverride(String path, Fi file, ContentType type) throws IOException{', 'Override path handed to setPath.'),
        'file': a('Variant', '        data = file.readString();', 'Override file descriptor.'),
        'type': a('String', '        this.type = type;', 'ContentType assigned first, as enum name.'),
        'file_text': a('String', '        data = file.readString();', 'file.readString result, precomputed.'),
        'old_data': a('String', '        data = file.readString();', 'Previous data, kept when readString throws.'),
        'error': a('Variant', '        data = file.readString();', 'IOException descriptor from readString, or null.'),
    }
    method_outputs = {
        'type': a('String', '        this.type = type;', 'Assigned type, mutated even on throw.'),
        'path': a('String', '        setPath(path);', 'Normalized path from the setPath sibling.'),
        'name': a('String', '        setPath(path);', 'Asset name from the setPath sibling.'),
        'data': a('String', '        data = file.readString();', 'New data, or old data on throw.'),
        'ops': a('Array', '        data = file.readString();', 'Ordered descriptor ops.'),
        'error': a('Variant', '        data = file.readString();', 'Propagated error descriptor or null.'),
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
        ('N2790', OWNER, 'source_content_asset_read_override_state', JAVA_FILE, 'mindustry.mod.data.ContentAsset', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentAsset.readOverride(String, Fi, ContentType) state from ContentAsset.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentAsset.readOverride(String, Fi, ContentType) state from ContentAsset.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2790', {})
    source_symbols.upsert_source_slice(GODOT, 'N2790', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.data.ContentAsset'),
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

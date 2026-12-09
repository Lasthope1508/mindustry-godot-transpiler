"""Register DataAsset.compareTo(DataAsset) (N2621, bundled).

DataAsset.compareTo(DataAsset) (DataAsset.java) is
one of the ten bundled methods of N2621 (batch
C8-29 SLOT-A6, Tier A -- the C8-28 DataAsset
family):
    public int compareTo(DataAsset asset){
        return path.compareTo(asset.path);
on `DataAsset` (DataAsset.java),
a class of mindustry.mod.data. Frame: the frame
supplies every value the body reads already
computed; the GD function keeps the Java
branch order and formula exactly.
GD home: SourceDataAssetState.gd (NEW -- home of the
DataAsset family) (canonical-only -- the java_source
has no "/type/" segment, nothing mirrors into
the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD a3b77596 (2026-12-08)
that the java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
DataAsset.compareTo(DataAsset). The other nine methods
of the bundle have their own register
scripts and merge into the SAME N2621 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/data/DataAsset.java'
PROOF = '/root/C08DataAssetCompareToProof'
OWNER = 'SourceDataAssetState.source_data_asset_compare_to_state'
TESTS = [
    'test_c08_data_asset_compare_to_registration',
    'test_all_c08_data_asset_compare_to_input_evidence_is_exact',
    'test_data_asset_compare_to_state',
    'test_reference_graph_and_actual_c08_data_asset_compare_to'
]
# The slice sources the N2621 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/data/DataAsset.java',
]
DECL = '    public int compareTo(DataAsset asset){'
FORMULA = '        return path.compareTo(asset.path);'
EXACT_EXPRS = ['    public int compareTo(DataAsset asset){', '        int cmp = getType().compareTo(asset.getType());', '        if(cmp != 0) return cmp;', '        return path.compareTo(asset.path);', '    }', 'public abstract class DataAsset implements Comparable<DataAsset>{']
JAVA_METHOD = 'DataAsset.compareTo(DataAsset)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['DataAsset.compareTo(DataAsset) Windows Godot proof -- debt in GOAL.md section 5: the N2621 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataAsset.compareTo(DataAsset) is CLEAN, verified by the main thread (2026-12-08, HEAD a3b77596): java_method 0-hit (whitespace-normalized), the decl+return pair 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).', 'Frame (C8-28 SLOT-A6): the frame supplies the two type ordinals (DataAssetType enum order: patch 0, content 1, bundle 2, image 3, sound 4, music 5) and the two paths already read; GD applies the ordinal-then-path sign rule. Int/String compare only -- never a float helper.', 'LIMIT: String.compareTo is lexicographic by UTF-16 code unit in Java; GD < and > on String compare by Unicode code point -- identical for ASCII (and for all BMP text), possibly different for non-BMP characters. Proofs pin ASCII paths only; the limit is recorded here, not hidden.', 'Bundled-slice note: this script registers ONLY DataAsset.compareTo(DataAsset); the other nine methods of N2621 have their own register scripts and merge into the SAME N2621 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent), idempotent and order preserving. ContentAsset overrides compareTo (ContentAsset.java:78-85, compares ContentType first) -- that override is a SEPARATE method and is NOT in this slice.']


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
        'type_ordinal': a('int', '        int cmp = getType().compareTo(asset.getType());', 'The ordinal of this asset type the frame read (DataAssetType enum order: patch 0, content 1, bundle 2, image 3, sound 4, music 5).'),
        'other_type_ordinal': a('int', '        int cmp = getType().compareTo(asset.getType());', 'The ordinal of the other asset type the frame read.'),
        'path': a('String', '        return path.compareTo(asset.path);', 'This asset path field (DataAsset.java:18).'),
        'other_path': a('String', '        return path.compareTo(asset.path);', 'The other asset path field.'),
    }
    method_outputs = {
        'compare_to': a('int', '        return path.compareTo(asset.path);', 'The ordering sign: type-ordinal sign first, then the path String.compareTo sign (DataAsset.java:123-127) -- a real int (TYPE_INT).'),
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
        ('N2621', OWNER, 'source_data_asset_compare_to_state', JAVA_FILE, 'mindustry.mod.data.DataAsset', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataAsset.compareTo(DataAsset) state from core/src/mindustry/mod/data/DataAsset.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataAsset.compareTo(DataAsset) state from core/src/mindustry/mod/data/DataAsset.java.'))
        all_names.extend(names)

    # The N2621 ledger entry is shared by the ten bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2621', {})
    source_symbols.upsert_source_slice(GODOT, 'N2621', dict(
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

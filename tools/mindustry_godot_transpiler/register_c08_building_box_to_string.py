"""TypeIO.BuildingBox.toString() (N2644, bundled).

TypeIO.BuildingBox.toString() (core/src/mindustry/io/TypeIO.java) is one of the five
bundled methods of N2644 (batch C8-33,
C8-29 SLOT-B11, Tier B, the
toString x5 bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2644 ports TypeIO.BuildingBox.toString(), TypeIO.UnitBox.toString(), DataPatcher.FieldData.toString(), Mods.LoadedMod.toString(), Mods.ModMeta.toString()):
        public String toString(){
            return "BuildingBox{" +
            "pos=" + pos +
            '}';

Bundled-slice note: this script registers ONLY
the TypeIO.BuildingBox.toString(). The other four methods have
their own register scripts and merge into the
SAME N2644 ledger entry (combined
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
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08BuildingBoxToStringProof'
OWNER = 'SourceTypeIOState.source_building_box_to_string_state'
TESTS = ['test_c08_building_box_to_string_registration', 'test_all_c08_building_box_to_string_input_evidence_is_exact', 'test_building_box_to_string_state', 'test_reference_graph_and_actual_c08_building_box_to_string']
# The slice sources the N2644 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/io/TypeIO.java',
]
EXACT_EXPRS = ['        public String toString(){', '            return "BuildingBox{" +', '    public static class BuildingBox implements Boxed<Building>{']
JAVA_METHOD = 'TypeIO.BuildingBox.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['TypeIO.BuildingBox.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2644 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.BuildingBox.toString() is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `TypeIO.BuildingBox.toString()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_building_box_to_string_state` symbols before this slice. No GD function computes this yet.', 'The other four N2644 methods (TypeIO.UnitBox.toString(), DataPatcher.FieldData.toString(), Mods.LoadedMod.toString(), Mods.ModMeta.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the TypeIO.BuildingBox.toString().', 'The decl `        public String toString(){` is shared by many toString slices (decl-share only, not a twin: the BuildingBox decl+return pair is 0-hit in ledger exact_exprs, precedent N2493/N2583/N2636/N2638).', 'BuildingBox.unbox() is NOT taken here -- it calls live world.build(pos) (TypeIO.java:1323-1325); only the pure toString is ported. BuildingBox prints pos, UnitBox prints id -- do not copy the wrong field (draft B11 trap).']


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
        'pos': a('int', '            "pos=" + pos +', 'The pos field (TypeIO.java:1316).')
    }
    method_outputs = {
        'to_string': a('String', '            return "BuildingBox{" +', 'The toString result (TypeIO.java:1328-1331).')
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
        ('N2644', OWNER, 'source_building_box_to_string', JAVA_FILE, 'mindustry.io.TypeIO.BuildingBox', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.BuildingBox.toString() state from core/src/mindustry/io/TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.BuildingBox.toString() state from core/src/mindustry/io/TypeIO.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2644', {})
    source_symbols.upsert_source_slice(GODOT, 'N2644', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.TypeIO.BuildingBox'),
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

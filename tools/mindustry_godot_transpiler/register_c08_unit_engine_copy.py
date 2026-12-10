"""Register UnitType.UnitEngine.copy() (N2668, bundled).

UnitType.UnitEngine.copy() (UnitType.java:2057/2059) is one of the thirteen bundled
methods of N2668 (batch C8-38, C8-31 SLOT-A2, Tier A, MIRROR):
            public UnitEngine copy(){
        return (UnitEngine)clone();
on `    public static class UnitEngine implements Cloneable{` (UnitType.java). Frame: clone() copies the four fields
(x, y, radius, rotation -- UnitType.java:2007, set by the
constructor at 2010-2014), so the frame supplies the four
precomputed field values and GD returns them as a Dictionary;
the live UnitEngine is never carried into the frame. The
catch branch (CloneNotSupportedException -> RuntimeException
"fantastic", UnitType.java:2060-2061) is not modeled: a GD
copy of four plain floats cannot fail, so there is no failure
mode to port -- recorded in DEFERRED.

NOT a twin-register: the body line `return (UnitEngine)clone();` is 0-hit in ledger
exact_exprs (main-thread verified at HEAD b441a404), and the class
line is decl-share, not a body twin. One slice source for the method
itself: core/src/mindustry/type/UnitType.java.

Bundled-slice note: this script registers ONLY UnitType.UnitEngine.copy(). The other
twelve methods of N2668 have their own register scripts and merge
into the SAME N2668 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving. MIRROR: this is the method that
puts "/type/" into the bundle java_source, so the merged contract
(all 13 owners joined with "; ") mirrors into
source_modules/type_api_contracts.json and the N2668 ledger entry mirrors
into source_modules/type_slices.json (the N2661/N2662 precedent); the
merged contract is created by /tmp/merge_n2668.py AFTER all 13 register
scripts run, because merged contracts do NOT auto-generate from register tails.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
PROOF = '/root/C08UnitEngineCopyProof'
OWNER = 'SourceUnitTypeState.source_unit_engine_copy_state'
TESTS = [
    "test_c08_unit_engine_copy_registration",
    "test_all_c08_unit_engine_copy_input_evidence_is_exact",
    "test_unit_engine_copy_state",
    "test_reference_graph_and_actual_c08_unit_engine_copy"
]
# The slice sources the N2668 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/UnitType.java',
]
FORMULA = '                return (UnitEngine)clone();'
EXACT_EXPRS = [
    "        public UnitEngine copy(){",
    "                return (UnitEngine)clone();",
    "    public static class UnitEngine implements Cloneable{",
    "        public float x, y, radius, rotation;"
]
JAVA_METHOD = 'UnitType.UnitEngine.copy()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries).
DEFERRED = [
    "UnitType.UnitEngine.copy() Windows Godot proof -- debt in GOAL.md section 5: the N2668 proof runs headless on Linux here and waits for a Windows Godot run.",
    "UnitType.UnitEngine.copy() is CLEAN, verified by the main thread (2026-12-10, HEAD b441a404): java_method `UnitType.UnitEngine.copy()` is 0-hit, the decl+return pair is the twin test and this method return line `return (UnitEngine)clone();` is 0-hit in ledger exact_exprs, the registry has 0 sibling symbols before this slice. No twin-register needed.",
    "Frame (C8-31 SLOT-A2): clone() copies the four fields (x, y, radius, rotation -- UnitType.java:2007); the frame supplies the four precomputed field values and GD returns them as a Dictionary. The live UnitEngine is never carried into the frame.",
    "The catch branch (CloneNotSupportedException -> RuntimeException \"fantastic\", UnitType.java:2060-2061) is not modeled: a GD copy of four plain floats cannot fail, so there is no failure mode to port.",
    "The other twelve methods of the N2668 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY UnitType.UnitEngine.copy()."
]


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
        'x': a('float', '            this.x = x;', 'The UnitEngine field x (UnitType.java:2007, `public float x, y, radius, rotation;`, set by the constructor UnitType.java:2010-2014): the precomputed field value of the engine being copied.'),
        'y': a('float', '            this.y = y;', 'The UnitEngine field y (UnitType.java:2007, `public float x, y, radius, rotation;`, set by the constructor UnitType.java:2010-2014): the precomputed field value of the engine being copied.'),
        'radius': a('float', '            this.radius = radius;', 'The UnitEngine field radius (UnitType.java:2007, `public float x, y, radius, rotation;`, set by the constructor UnitType.java:2010-2014): the precomputed field value of the engine being copied.'),
        'rotation': a('float', '            this.rotation = rotation;', 'The UnitEngine field rotation (UnitType.java:2007, `public float x, y, radius, rotation;`, set by the constructor UnitType.java:2010-2014): the precomputed field value of the engine being copied.'),
    }
    method_outputs = {
        'x': a('float', FORMULA, 'The UnitEngine field x (UnitType.java:2007, `public float x, y, radius, rotation;`, set by the constructor UnitType.java:2010-2014): the precomputed field value of the engine being copied.'),
        'y': a('float', FORMULA, 'The UnitEngine field y (UnitType.java:2007, `public float x, y, radius, rotation;`, set by the constructor UnitType.java:2010-2014): the precomputed field value of the engine being copied.'),
        'radius': a('float', FORMULA, 'The UnitEngine field radius (UnitType.java:2007, `public float x, y, radius, rotation;`, set by the constructor UnitType.java:2010-2014): the precomputed field value of the engine being copied.'),
        'rotation': a('float', FORMULA, 'The UnitEngine field rotation (UnitType.java:2007, `public float x, y, radius, rotation;`, set by the constructor UnitType.java:2010-2014): the precomputed field value of the engine being copied.'),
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
        ('N2668', OWNER, 'source_unit_engine_copy', JAVA_FILE, 'mindustry.type.UnitType.UnitEngine', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnitType.UnitEngine.copy() state from UnitType.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnitType.UnitEngine.copy() state from UnitType.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2668', {})
    source_symbols.upsert_source_slice(GODOT, 'N2668', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.UnitType.UnitEngine'),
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

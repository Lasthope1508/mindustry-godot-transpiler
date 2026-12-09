"""Register MirrorFilter.left(Vec2, Vec2, Vec2) (N2613, bundled).

MirrorFilter.left(Vec2, Vec2, Vec2) (MirrorFilter.java:92-93) is one of the
eleven bundled methods of N2613 (batch C8-27
SLOT-A3, Tier A: mixed singles x11):
    boolean left(Vec2 a, Vec2 b, Vec2 c){
        return ((b.x - a.x)*(c.y - a.y) > (b.y - a.y)*(c.x - a.x));
on `public class MirrorFilter extends GenerateFilter{` (MirrorFilter.java:13).
Frame: left() is package-private (no modifier) and pure math on the three Vec2 arguments -- the frame supplies the six coordinates as floats; the GD function is the cross-product comparison itself. A package-private method is ported as a GD helper (the NetServer.invalid precedent in N2612).
GD home: SourceGenerateFilterState.gd (EXISTS -- the filter family home); MirrorFilter has no function in the file yet, so left() appends after the current last filter function.

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 3ac5172f (2026-12-08,
ledger 2066, registry 13257) that the
java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
MirrorFilter.left(Vec2, Vec2, Vec2). The other ten methods of
the bundle have their own register scripts and
merge into the SAME N2613 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.

Mirror note: the N2613 bundle's joined
java_source contains "/type/" (Planet.java
lives in mindustry/type/), so the bundle also
carries ONE merged contract keyed by the
joined godot_owner in the canonical
source_api_contracts.json, mirrored into
source_modules/type_api_contracts.json with
canonical_contract pointing at it, and the
slice entry appears in
source_modules/type_slices.json (both shards
are rebuilt from the canonical files by the
register-script tail loop).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/MirrorFilter.java'
PROOF = '/root/C08MirrorFilterLeftProof'
OWNER = 'SourceGenerateFilterState.source_mirror_filter_left_state'
TESTS = ['test_c08_mirror_filter_left_registration', 'test_all_c08_mirror_filter_left_input_evidence_is_exact', 'test_mirror_filter_left_state', 'test_reference_graph_and_actual_c08_mirror_filter_left']
# The slice sources the N2613 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = ['core/src/mindustry/maps/filters/MirrorFilter.java']
DECL = '    boolean left(Vec2 a, Vec2 b, Vec2 c){'
FORMULA = '        return ((b.x - a.x)*(c.y - a.y) > (b.y - a.y)*(c.x - a.x));'
EXACT_EXPRS = [
    '    boolean left(Vec2 a, Vec2 b, Vec2 c){',
    '        return ((b.x - a.x)*(c.y - a.y) > (b.y - a.y)*(c.x - a.x));',
    'public class MirrorFilter extends GenerateFilter{',
]
JAVA_METHOD = 'MirrorFilter.left(Vec2, Vec2, Vec2)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'MirrorFilter.left(Vec2, Vec2, Vec2) Windows Godot proof -- debt in GOAL.md section 5: the N2613 proof runs headless on Linux here and waits for a Windows Godot run.',
    'MirrorFilter.left(Vec2, Vec2, Vec2) is CLEAN, verified by the main thread (2026-12-08, HEAD 3ac5172f): java_method 0-hit (whitespace-normalized), the decl+return pair 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-27 SLOT-A3): left() is package-private and pure -- the six Vec2 coordinates arrive as floats and the GD function evaluates the comparison directly; no GenerateInput or live filter state is involved.',
    'Bundled-slice note: this script registers ONLY MirrorFilter.left(Vec2, Vec2, Vec2). The other ten methods of the N2613 bundle have their own register scripts and merge into the SAME N2613 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'The comparison is STRICT (>): a collinear c (cross product exactly 0) is NOT left -- the proof pins the collinear case. The operand order matters: (b-a) x (c-a), not (c-a) x (b-a); swapping flips the sign.',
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
        'ax': a('float', FORMULA, 'The a.x component (MirrorFilter.java:92-93): the first point of the half-line test.'),
        'ay': a('float', FORMULA, 'The a.y component (MirrorFilter.java:92-93).'),
        'bx': a('float', FORMULA, 'The b.x component (MirrorFilter.java:92-93): the second point, defining the line direction with a.'),
        'by': a('float', FORMULA, 'The b.y component (MirrorFilter.java:92-93).'),
        'cx': a('float', FORMULA, 'The c.x component (MirrorFilter.java:92-93): the tested point.'),
        'cy': a('float', FORMULA, 'The c.y component (MirrorFilter.java:92-93).'),
    }
    method_outputs = {
        'left': a('bool', FORMULA, 'Whether c lies strictly left of the directed line a->b (MirrorFilter.java:93): the 2D cross product comparison -- a real bool (TYPE_BOOL), not int 1.'),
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
        ('N2613', OWNER, 'source_mirror_filter_left_state', JAVA_FILE, 'mindustry.maps.filters.MirrorFilter', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MirrorFilter.left(Vec2, Vec2, Vec2) state from MirrorFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MirrorFilter.left(Vec2, Vec2, Vec2) state from MirrorFilter.java.'))
        all_names.extend(names)

    # The N2613 ledger entry is shared by the eleven bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2613', {})
    source_symbols.upsert_source_slice(GODOT, 'N2613', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.MirrorFilter'),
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

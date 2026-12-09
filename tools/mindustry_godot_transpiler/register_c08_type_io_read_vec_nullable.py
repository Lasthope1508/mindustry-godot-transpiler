"""Register TypeIO.readVecNullable(Reads) (N2653, bundled).

TypeIO.readVecNullable(Reads) (TypeIO.java:894-897) is one
of the six bundled TypeIO composite decodes of
N2653 (batch C8-35 SLOT-B2, Tier B):
    public static @Nullable Vec2 readVecNullable(Reads read){
        float x = read.f(), y = read.f();
        return Float.isNaN(x) || Float.isNaN(y) ? null : new Vec2(x, y);
    }
on `public class TypeIO` (TypeIO.java:39). Frame:
the GD function receives the two already-read
floats and returns {"vec": null} when either is
NaN, else {"vec": {"x", "y"}} -- the same dict
shape readVec2 returns, carried under the "vec"
key (the readContent precedent: a nullable
value rides inside the Dictionary envelope as
a Variant). The contract validator only
accepts return_type Dictionary or void, so the
nullable Vec2 cannot be a bare Variant return.
(The draft says "Nullable Vec3 (flag byte + 3
floats)"; the pinned upstream body is a Vec2
with a NaN sentinel on two floats -- the Java
wins.)
New GD home: SourceTypeIOState.gd (canonical-only
-- TypeIO lives in io/, nothing mirrors into
the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 1452548b (2026-12-09)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_type_io_read_vec_nullable_state` symbols
and the GD symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
TypeIO.readVecNullable(Reads). The other five methods
of the bundle have their own register scripts and
merge into the SAME N2653 ledger entry
(combined java_method / godot_owner /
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
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOReadVecNullableProof'
OWNER = 'SourceTypeIOState.source_type_io_read_vec_nullable_state'
TESTS = ['test_c08_type_io_read_vec_nullable_registration', 'test_all_c08_type_io_read_vec_nullable_input_evidence_is_exact', 'test_type_io_read_vec_nullable_state', 'test_reference_graph_and_actual_c08_type_io_read_vec_nullable']
# The slice sources the N2653 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/io/TypeIO.java',
]
DECL = '    public static @Nullable Vec2 readVecNullable(Reads read){'
FORMULA = '        return Float.isNaN(x) || Float.isNaN(y) ? null : new Vec2(x, y);'
EXACT_EXPRS = ['    public static @Nullable Vec2 readVecNullable(Reads read){', '        float x = read.f(), y = read.f();', '        return Float.isNaN(x) || Float.isNaN(y) ? null : new Vec2(x, y);', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.readVecNullable(Reads)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'TypeIO.readVecNullable(Reads) Windows Godot proof -- debt in GOAL.md section 5: the N2653 proof runs headless on Linux here and waits for a Windows Godot run.',
    'TypeIO.readVecNullable(Reads) is CLEAN, verified by the main thread (2026-12-09, HEAD 1452548b): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_type_io_read_vec_nullable_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-30 SLOT-B2, draft corrected): The frame supplies the two already-read floats as `fx` and `fy` (precomputed; there is no stream in GD); GD returns {"vec": null} when either is NaN, else {"vec": {"x": fx, "y": fy}} -- the same dict shape readVec2 returns, carried under the "vec" key (the readContent precedent: a nullable value rides inside the Dictionary envelope as a Variant). The contract validator only accepts return_type Dictionary or void, so the nullable Vec2 cannot be a bare Variant return. The draft said "Nullable Vec3 (flag byte + 3 floats)"; the pinned upstream body (TypeIO.java:894-897) is a Vec2 with a NaN sentinel on two floats -- the Java wins.',
    'Bundled-slice note: this script registers ONLY TypeIO.readVecNullable(Reads). The other five TypeIO composite decodes of the N2653 bundle have their own register scripts and merge into the SAME N2653 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'NOT the non-nullable readVec2(Reads) (TypeIO.java:913-914, returns new Vec2 unconditionally): readVecNullable differs in both the @Nullable annotation and the NaN guard; the decl+return pair is 0-hit, so the two methods are distinct slots.',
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
        'fx': a('float', FORMULA, 'The first already-read float the Reads stream produced (TypeIO.java:895): the x component.'),
        'fy': a('float', FORMULA, 'The second already-read float the Reads stream produced (TypeIO.java:895): the y component.')
    }
    method_outputs = {
        'vec': a('Variant', FORMULA, 'The nullable Vec2: null when either float is NaN, else {"x", "y"} (TypeIO.java:896).')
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
        ('N2653', OWNER, 'source_type_io_read_vec_nullable_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.readVecNullable(Reads) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.readVecNullable(Reads) state from TypeIO.java.'))
        all_names.extend(names)

    # The N2653 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2653', {})
    source_symbols.upsert_source_slice(GODOT, 'N2653', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.TypeIO'),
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

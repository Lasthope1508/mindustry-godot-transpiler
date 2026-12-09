"""Register Planet.addParentOffset(Vec3) (N2657, bundled).

Planet.addParentOffset(Vec3) (Planet.java:366-373) is
one of the six bundled planet/sector compute methods
of N2657 (batch C8-36 SLOT-B6, Tier B, MIRROR):
    public Vec3 addParentOffset(Vec3 in){
        //planets with no parents are at the center, so they appear at 0,0
        if(parent == null || Mathf.zero(orbitRadius)){
            return in;
        }

        float angle = getOrbitAngle();
        return in.add(Angles.trnsx(angle, orbitRadius), 0, Angles.trnsy(angle, orbitRadius));
    }
on `public class Planet extends UnlockableContent`
(Planet.java:31). Frame: the live
getOrbitAngle() call is precomputed as
orbit_angle (that callee is blocked via the
Net.client() twin N804 -- never ported here);
GD only applies the arc Angles.trnsx/trnsy
trig (degrees: cos/sin of the angle times the
orbit radius) on x/z. Mathf.zero is |x| <= 1e-6
(arc Mathf.java:522-523, FLOAT_ROUNDING_ERROR).
GD home: SourceContentRegistryRuntimeState.gd
(mirror -- Planet lives in type/, so the merged
N2657 contract mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 86aa152d (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_planet_add_parent_offset_state` symbols
and the GD symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Planet.addParentOffset(Vec3). The other five
methods of the bundle have their own register
scripts and merge into the SAME N2657 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is
idempotent and order preserving, so the scripts
run in bundle order and any single run leaves
the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetAddParentOffsetProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_add_parent_offset_state'
TESTS = ['test_c08_planet_add_parent_offset_registration', 'test_all_c08_planet_add_parent_offset_input_evidence_is_exact', 'test_planet_add_parent_offset_state', 'test_reference_graph_and_actual_c08_planet_add_parent_offset']
# The slice sources the N2657 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/Planet.java',
]
DECL = '    public Vec3 addParentOffset(Vec3 in){'
FORMULA = '        return in.add(Angles.trnsx(angle, orbitRadius), 0, Angles.trnsy(angle, orbitRadius));'
EXACT_EXPRS = ['    public Vec3 addParentOffset(Vec3 in){', '        //planets with no parents are at the center, so they appear at 0,0', '        if(parent == null || Mathf.zero(orbitRadius)){', '            return in;', '        float angle = getOrbitAngle();', '        return in.add(Angles.trnsx(angle, orbitRadius), 0, Angles.trnsy(angle, orbitRadius));', 'public class Planet extends UnlockableContent{']
JAVA_METHOD = 'Planet.addParentOffset(Vec3)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Planet.addParentOffset(Vec3) Windows Godot proof -- debt in GOAL.md section 5: the N2657 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Planet.addParentOffset(Vec3) is CLEAN, verified by the main thread (2026-12-10, HEAD 86aa152d): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_planet_add_parent_offset_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B6): The frame supplies the live getOrbitAngle() call precomputed as `orbit_angle` (that callee is blocked via the Net.client() twin N804 -- never ported here), `parent_present` (parent != null) and `orbit_radius`; GD only applies the arc Angles.trnsx/trnsy trig (degrees) on x/z, returning the input vector unchanged when there is no parent or the orbit radius is zero (arc Mathf.zero is |x| <= 1e-6, Mathf.java:522-523).',
    'Bundled-slice note: this script registers ONLY Planet.addParentOffset(Vec3). The other five planet/sector compute methods of the N2657 bundle have their own register scripts and merge into the SAME N2657 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Unit trap (N2608 lesson): arc Angles.trnsx/trnsy take DEGREES -- GD uses deg_to_rad before cos/sin, never radians directly; proofs compare trig results with is_equal_approx because GD cos/sin of 90/180 degrees carry float64 residue.',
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
        'in_vec': a('Vector3', DECL, 'The input vector (Planet.java:366), returned unchanged when there is no parent or the orbit radius is zero, offset on x/z otherwise.'),
        'parent_present': a('bool', '        if(parent == null || Mathf.zero(orbitRadius)){', 'Whether this planet has a parent (Planet.java:368), precomputed.'),
        'orbit_radius': a('float', '        if(parent == null || Mathf.zero(orbitRadius)){', 'The orbit radius (Planet.java:368), precomputed; zero (arc Mathf.zero, |x| <= 1e-6) means no offset.'),
        'orbit_angle': a('float', '        float angle = getOrbitAngle();', 'The precomputed orbit angle in degrees (Planet.java:371): the live getOrbitAngle() call, blocked via the Net.client() twin N804 and never ported here.'),
    }
    method_outputs = {
        'offset': a('Vector3', FORMULA, 'The offset vector (Planet.java:372): in + (orbitRadius * cosDeg(angle), 0, orbitRadius * sinDeg(angle)), or in unchanged.')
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
        ('N2657', OWNER, 'source_planet_add_parent_offset_state', JAVA_FILE, 'mindustry.type.Planet', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Planet.addParentOffset(Vec3) state from Planet.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Planet.addParentOffset(Vec3) state from Planet.java.'))
        all_names.extend(names)

    # The N2657 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2657', {})
    source_symbols.upsert_source_slice(GODOT, 'N2657', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Planet'),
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

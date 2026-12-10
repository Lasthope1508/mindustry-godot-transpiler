"""Register Planet.updateTotalRadius() (N2675, bundled).

Planet.updateTotalRadius() (Planet.java:337-343) is one of the
four bundled methods of N2675 (batch C8-39, C8-32 SLOT-B6, Tier
B, MIRROR): the total radius recompute -- start at the own
radius, then max with each child outer bound (orbitRadius +
totalRadius) -- on `public class Planet extends
UnlockableContent{` (Planet.java:31). VOID in Java (mutates the
totalRadius field); GD returns the recomputed value in the
Dictionary envelope. Frame (draft C8-32 SLOT-B6): the radius
plus the children as an Array of orbit_radius/total_radius
step dicts; the live Planet objects are never carried into
the frame.

NOT a twin-register: java_method `Planet.updateTotalRadius()`
is 0-hit in the ledger and the distinctive body lines are
0-hit in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD a244c327). One slice source for
the method itself: core/src/mindustry/type/Planet.java.

Bundled-slice note: this script registers ONLY
Planet.updateTotalRadius(). The other three methods of N2675
(Planet.getOrbitAngle(), Planet.getTransform(Mat3D),
Planet.lookAt(Sector, Vec3)) have their own register scripts
and merge into the SAME N2675 ledger entry (combined
java_method / godot_owner / runtime_proof joined with "; ",
the N1800/N1999 precedent); the merge is idempotent and
order preserving, so the scripts run in Java order. MIRROR:
java_source is under /type/, so after all four register
scripts run, the merged contract keyed by the "; "-joined
godot_owner is created manually (upsert_source_api_contract
+ shard rebuild, slices shard before contracts shard) -- it
does not auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetUpdateTotalRadiusProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_update_total_radius_state'
TESTS = ['test_c08_planet_update_total_radius_registration', 'test_all_c08_planet_update_total_radius_input_evidence_is_exact', 'test_planet_update_total_radius_state', 'test_reference_graph_and_actual_c08_planet_update_total_radius']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public void updateTotalRadius(){', '        totalRadius = radius;', '        for(Planet planet : children){', '            //max with highest outer bound planet', '            totalRadius = Math.max(totalRadius, planet.orbitRadius + planet.totalRadius);', 'public class Planet extends UnlockableContent{']
JAVA_METHOD = 'Planet.updateTotalRadius()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Planet.updateTotalRadius() Windows Godot proof -- debt in GOAL.md section 5: the N2675 proof runs headless on Linux here and waits for a Windows Godot run.', 'Planet.updateTotalRadius() is CLEAN, verified at HEAD a244c327: java_method `Planet.updateTotalRadius()` is 0-hit in the ledger, the distinctive body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_planet_update_total_radius` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B6): the radius plus the children as an Array of step dicts (orbit_radius, total_radius); GD starts the total at the own radius and takes the max with each child outer bound. The live Planet objects are never carried into the frame.', 'VOID modeling: Java mutates the totalRadius field (Planet.java:73) and returns nothing; GD returns the recomputed total_radius in the Dictionary envelope (the validator rule).', 'The other three methods of the N2675 bundle (Planet.getOrbitAngle(), Planet.getTransform(Mat3D), Planet.lookAt(Sector, Vec3)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Planet.updateTotalRadius().', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all four register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'radius': a('float', '        totalRadius = radius;', 'The precomputed radius field (Planet.java:57, read at 338): the sphere radius the total starts from before child outer bounds are considered.'),
        'children': a('Array', '        for(Planet planet : children){', 'The precomputed children (Planet.java:157, iterated at 339) as an Array of step dicts (orbit_radius Planet.java:71, total_radius Planet.java:73); each child outer bound is orbitRadius + totalRadius (Planet.java:341). The live Planet objects are never carried into the frame.'),
    }
    method_outputs = {
        'total_radius': a('float', '            totalRadius = Math.max(totalRadius, planet.orbitRadius + planet.totalRadius);', 'The recomputed totalRadius (Planet.java:73, assigned at 338 and 341): the max of the own radius and every child outer bound; returned in the envelope because the Java method is VOID.'),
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
        ('N2675', OWNER, 'source_planet_update_total_radius', JAVA_FILE, 'mindustry.type.Planet', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Planet.updateTotalRadius() state from Planet.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Planet.updateTotalRadius() state from Planet.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2675', {})
    source_symbols.upsert_source_slice(GODOT, 'N2675', dict(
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

"""Planet.getSector(Ray, float) register (N2724, bundled).

Planet.getSector(Ray, float) is one of the six bundled type/content seq + Planet rules/sector methods of N2724 (batch C8-49, C8-35 SLOT-B10, Tier B, MIRROR).
Frame (draft C8-35 SLOT-B10): the intersect(ray, radius) result precomputed (Vector3 or null), the planet position, the getRotation() degrees precomputed, the radius and sector descriptors (id + tile_v) in list order; GD subtracts position, rotates around Y by the rotation, and picks the sector minimizing dst2 against tile_v scaled to radius (arc Seq.min Floatf semantics). The Ray and the randomSeed/orbit callees are never in the frame.

NOT a twin-register: java_method `Planet.getSector(Ray, float)` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD 34b9eacc). One slice source
for the method itself: core/src/mindustry/type/Planet.java.

Bundled-slice note: this script registers ONLY
Planet.getSector(Ray, float). The other five methods of N2724 (ItemSeq.each(ItemConsumer), ItemSeq.add(ItemModule), PayloadSeq.removeAll(Boolf<UnlockableContent>), Planet.applyRules(Rules, boolean), ErekirTechTree.rebalanceBullet(BulletType))
have their own register scripts and merge into the SAME
N2724 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR: the bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners (including the content/ owner) is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
JAVA_CLASS = 'mindustry.type.Planet'
PROOF = '/root/C08PlanetGetSectorRayRadiusProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_get_sector_ray_radius_state'
PREFIX = 'source_planet_get_sector_ray_radius'
TESTS = ['test_c08_planet_get_sector_ray_radius_registration', 'test_all_c08_planet_get_sector_ray_radius_input_evidence_is_exact', 'test_planet_get_sector_ray_radius_state', 'test_reference_graph_and_actual_c08_planet_get_sector_ray_radius']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public @Nullable Sector getSector(Ray ray, float radius){', '        Vec3 vec = intersect(ray, radius);', '        if(vec == null) return null;', '        vec.sub(position).rotate(Vec3.Y, getRotation());', '        return sectors.min(t -> Tmp.v31.set(t.tile.v).setLength(radius).dst2(vec));']
JAVA_METHOD = 'Planet.getSector(Ray, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Planet.getSector(Ray, float) Windows Godot proof -- debt in GOAL.md section 5: the N2724 proof runs headless on Linux here and waits for a Windows Godot run.', 'Planet.getSector(Ray, float) is CLEAN, verified at HEAD 34b9eacc: java_method `Planet.getSector(Ray, float)` is 0-hit in the ledger (exact, shorthand and raw-type forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_planet_get_sector_ray_radius` symbols before this slice. No twin-register needed.', 'Frame (C8-35 SLOT-B10): the intersect(ray, radius) result precomputed (Vector3 or null), the planet position, the getRotation() degrees precomputed, the radius and sector descriptors (id + tile_v) in list order; GD subtracts position, rotates around Y by the rotation, and picks the sector minimizing dst2 against tile_v scaled to radius (arc Seq.min Floatf semantics). The Ray and the randomSeed/orbit callees are never in the frame. GD returns the result in the Dictionary envelope and never mutates frame inputs.', 'TRAP (tie goes to the last sector): arc Seq.min uses val <= min, so an exact dst2 tie replaces the earlier sector.', 'TRAP (miss is null): a null intersect returns null before any sector scan, and an empty sector list also returns null.', 'The other five methods of the N2724 bundle (ItemSeq.each(ItemConsumer), ItemSeq.add(ItemModule), PayloadSeq.removeAll(Boolf<UnlockableContent>), Planet.applyRules(Rules, boolean), ErekirTechTree.rebalanceBullet(BulletType)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Planet.getSector(Ray, float).', 'MIRROR: the bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners (including the content/ ErekirTechTree owner) is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.']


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
        'intersect': a('Variant', '        Vec3 vec = intersect(ray, radius);', 'The intersect(ray, radius) result precomputed: a Vector3 hit point or null on a miss; the Ray is never in the frame.'),
        'position': a('Vector3', '        vec.sub(position).rotate(Vec3.Y, getRotation());', 'The planet position subtracted from the hit point.'),
        'rotation': a('float', '        vec.sub(position).rotate(Vec3.Y, getRotation());', 'The getRotation() result in degrees, precomputed (its randomSeed/orbit callees are not ported or quoted here).'),
        'radius': a('float', '        return sectors.min(t -> Tmp.v31.set(t.tile.v).setLength(radius).dst2(vec));', 'The radius each sector tile vector is scaled to before dst2.'),
        'sectors': a('Array', '        return sectors.min(t -> Tmp.v31.set(t.tile.v).setLength(radius).dst2(vec));', 'Sector descriptors in list order: id plus tile_v Vector3.'),
    }
    method_outputs = {
        'sector': a('Variant', '        return sectors.min(t -> Tmp.v31.set(t.tile.v).setLength(radius).dst2(vec));', 'The nearest sector id, or null on a miss or an empty sector list.'),
        'has_sector': a('bool', '        if(vec == null) return null;', 'True exactly when a sector was returned.'),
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
        ('N2724', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2724', {})
    source_symbols.upsert_source_slice(GODOT, 'N2724', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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

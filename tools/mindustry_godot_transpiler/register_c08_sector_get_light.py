"""Register Sector.getLight() (N2608, bundled).

Sector.getLight() (Sector.java:195-199) is one of
the eight bundled methods of N2608 (batch C8-26
SLOT-A3, Tier A, plan doc §7.3 -- the whole
Planet/Sector/UnitType leftovers bundle bundles into
1 slice number: same GD home, same frame; N2608 ports
getStartSector + getLightNormal + getLight + getSize
+ toString + project + needsBodyOutline +
shieldColor):
    public float getLight(){
        Vec3 normal = Tmp.v31.set(tile.v).rotate(Vec3.Y, -planet.getRotation()).nor();
        Vec3 light = Tmp.v32.set(planet.solarSystem.position).sub(planet.position).nor();
        //lightness in [0, 1]
        return (normal.dot(light) + 1f) / 2f;
    }
on `public class Sector` (Sector.java:23). Pure Vec3
math on precomputed values: the tile direction
rotated by the planet rotation, dotted with the
direction from the planet to its solar system,
remapped from [-1, 1] to [0, 1]. Four input symbols
(tile_v + planet_rotation + solar_system_position +
planet_position) + one result symbol (light). The
body calls the live planet.getRotation() (universe
time); the frame carries the rotation PRECOMPUTED
and this slice does NOT port getRotation().

CORRECTION (verified against arc + Java, not from
the draft): arc Vec3.rotate(Vec3 axis, float
degrees) takes DEGREES (arc Vec3.java:432-437) and
Planet.getRotation() returns DEGREES
(Planet.java:355-362, modulo 360), while GDScript
Vector3.rotated(axis, angle) takes RADIANS. The
draft's bare `rotated(UP, -r)` would rotate by
-r radians and is wrong; the GD port converts with
deg_to_rad(-planet_rotation), the deg_to_rad
precedent of SourceBeamDrillBuildState.gd:692.
The proof pins a 90-degree rotation to catch a
radians mix-up (degrees give light 1.0, radians
would give ~0.947).

NOT a twin-register: the distinctive body
literals (the two Vec3 lines + the return line)
paired with the decl `public float getLight(){`
are 0-hit in ledger exact_exprs (main-thread
verified). One slice source for the method itself:
Sector.java.

Bundled-slice note: this script registers ONLY
the Sector getLight. The other seven methods
have their own register scripts and merge into the
SAME N2608 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in Java
order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SECTOR = 'core/src/mindustry/type/Sector.java'
PROOF = '/root/C08SectorGetLightProof'
GET_LIGHT_OWNER = 'SourceContentRegistryRuntimeState.source_sector_get_light_state'
TESTS = ['test_c08_sector_get_light_registration', 'test_all_c08_sector_get_light_input_evidence_is_exact', 'test_sector_get_light_state', 'test_reference_graph_and_actual_c08_sector_get_light']
# The 1 slice source the N2608 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Sector.java',
]
FORMULA = '        return (normal.dot(light) + 1f) / 2f;'
EXACT_EXPRS = [
    '    public float getLight(){',
    '        Vec3 normal = Tmp.v31.set(tile.v).rotate(Vec3.Y, -planet.getRotation()).nor();',
    '        Vec3 light = Tmp.v32.set(planet.solarSystem.position).sub(planet.position).nor();',
    FORMULA,
    'public class Sector{',
]
JAVA_METHOD = 'Sector.getLight()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Sector.getLight() Windows Godot proof -- debt in GOAL.md section 5: the N2608 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Sector.getLight() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `Sector.getLight()` is 0-hit (whitespace-normalized), the decl+return pair (`public float getLight(){` + `return (normal.dot(light) + 1f) / 2f;`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_sector_get_light` symbols before this slice. No GD function computes the Sector light dot product yet.',
    'The other seven Planet/Sector/UnitType methods of the N2608 bundle (Planet.getStartSector(), Planet.getLightNormal(), Sector.getSize(), Sector.toString(), SectorRect.project(float, float), UnitType.needsBodyOutline(), UnitType.shieldColor(Unit)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Sector getLight.',
    'DEGREES, not radians (correction of the draft): arc Vec3.rotate(Vec3.Y, -r) takes DEGREES (arc Vec3.java:432-437) and Planet.getRotation() returns DEGREES (Planet.java:355-362); GDScript Vector3.rotated takes RADIANS, so the GD port converts with deg_to_rad(-planet_rotation). The frame carries planet_rotation PRECOMPUTED in degrees (the Java getRotation() value) -- getRotation() itself is live universe time and is NOT ported here. Rotation preserves length, so GD rotates-then-normalizes exactly like Java (rotate().nor()); nor() on a zero vector is zero on both sides, so coincident positions give the 0.5 midpoint.',
    'Planet.getRotation() is NOT ported here (live universe time, Planet.java:355-362) and this slice holds no claim on it.',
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
    def a(typ, expr, rule, source=SECTOR, **extra):
        return backed(typ, source, expr, rule, **extra)

    get_light_inputs = {
        'tile_v': a('Vector3', '    public final Ptile tile;', 'The tile direction (Sector.java:195-199, `tile.v` in `Tmp.v31.set(tile.v)`; field `tile`, Sector.java:29, `public final Ptile tile;`): the sector tile\'s direction vector, precomputed as a Vector3 -- the live Sector is never carried into the frame.'),
        'planet_rotation': a('float', 'planet.getRotation()', 'The planet rotation in DEGREES (Sector.java:195-199, `planet.getRotation()` in the rotate call; Planet.getRotation() returns degrees, Planet.java:355-362): the rotation, PRECOMPUTED -- getRotation() itself is live universe time and is not ported. GD converts to radians with deg_to_rad because Vector3.rotated takes radians.'),
        'solar_system_position': a('Vector3', 'planet.solarSystem.position', 'The solar-system position (Sector.java:195-199, `planet.solarSystem.position` in `Tmp.v32.set(planet.solarSystem.position)`): the position of the planet\'s solar system, precomputed as a Vector3 -- the live Planet is never carried into the frame.'),
        'planet_position': a('Vector3', 'planet.position', 'The planet position (Sector.java:195-199, `planet.position` in `.sub(planet.position)`): the planet\'s own position, precomputed as a Vector3 -- the live Planet is never carried into the frame.'),
    }
    get_light_outputs = {
        'light': a('float', FORMULA, 'The light dot product of this sector (Sector.java:195-199, `return (normal.dot(light) + 1f) / 2f;`): the rotated tile normal dotted with the light direction, remapped from [-1, 1] to [0, 1] -- a real float (TYPE_FLOAT), 0.5 when both vectors are zero.'),
    }
    return get_light_inputs, get_light_outputs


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
    get_light_inputs, get_light_outputs = definitions()

    entries = [
        ('N2608', GET_LIGHT_OWNER, 'source_sector_get_light_state', SECTOR, 'mindustry.type.Sector', JAVA_METHOD, get_light_inputs, get_light_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Sector.getLight() state from Sector.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Sector.getLight() state from Sector.java.'))
        all_names.extend(names)

    # The N2608 ledger entry is shared by the eight bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2608', {})
    source_symbols.upsert_source_slice(GODOT, 'N2608', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), SECTOR),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Sector'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), GET_LIGHT_OWNER),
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

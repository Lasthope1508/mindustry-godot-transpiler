"""Register Planet.getLightNormal() (N2608, bundled).

Planet.getLightNormal() (Planet.java:345-347) is one of
the eight bundled methods of N2608 (batch C8-26
SLOT-A3, Tier A, plan doc §7.3 -- the whole
Planet/Sector/UnitType leftovers bundle bundles into
1 slice number: same GD home, same frame; N2608 ports
getStartSector + getLightNormal + getLight + getSize
+ toString + project + needsBodyOutline +
shieldColor):
    public Vec3 getLightNormal(){
        return Tmp.v31.set(solarSystem.position).sub(position).nor();
    }
on `public class Planet extends UnlockableContent`
(Planet.java:31). Pure Vec3 math on two precomputed
positions: the normalized direction from the planet
position to its solar-system position. Two input
symbols (solar_system_position + position) + one
result symbol (light_normal). Java returns an alias
of the static temp Tmp.v31; GD returns a fresh
Vector3 value (the C8-25 F20 design).

NOT a twin-register: the distinctive body
literal `return Tmp.v31.set(solarSystem.position).sub(position).nor();`
paired with the decl `public Vec3 getLightNormal(){`
is 0-hit in ledger exact_exprs (main-thread verified).
One slice source for the method itself: Planet.java.

Bundled-slice note: this script registers ONLY
the Planet getLightNormal. The other seven methods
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
PLANET = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetGetLightNormalProof'
GET_LIGHT_NORMAL_OWNER = 'SourceContentRegistryRuntimeState.source_planet_get_light_normal_state'
TESTS = ['test_c08_planet_get_light_normal_registration', 'test_all_c08_planet_get_light_normal_input_evidence_is_exact', 'test_planet_get_light_normal_state', 'test_reference_graph_and_actual_c08_planet_get_light_normal']
# The 1 slice source the N2608 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Planet.java',
]
FORMULA = '        return Tmp.v31.set(solarSystem.position).sub(position).nor();'
EXACT_EXPRS = [
    '    public Vec3 getLightNormal(){',
    FORMULA,
    'public class Planet extends UnlockableContent{',
]
JAVA_METHOD = 'Planet.getLightNormal()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Planet.getLightNormal() Windows Godot proof -- debt in GOAL.md section 5: the N2608 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Planet.getLightNormal() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `Planet.getLightNormal()` is 0-hit (whitespace-normalized), the decl+return pair (`public Vec3 getLightNormal(){` + `return Tmp.v31.set(solarSystem.position).sub(position).nor();`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_planet_get_light_normal` symbols before this slice. No GD function computes the Planet light normal yet.',
    'The other seven Planet/Sector/UnitType methods of the N2608 bundle (Planet.getStartSector(), Sector.getLight(), Sector.getSize(), Sector.toString(), SectorRect.project(float, float), UnitType.needsBodyOutline(), UnitType.shieldColor(Unit)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Planet getLightNormal.',
    'The frame carries the solar-system position (`solarSystem.position`, field `solarSystem` Planet.java:155) and the planet position (field `position`, Planet.java:47, `public Vec3 position = new Vec3();`) as precomputed Vector3s -- the live Planet is never carried into the frame. Java returns an alias of the static temp Tmp.v31; GD returns a fresh Vector3 value. Coincident positions give the zero vector on both sides (arc nor() on zero is zero; GD Vector3.ZERO.normalized() is zero) -- the proof pins that case.',
    'Planet.getRotation() is NOT ported here (live universe time) and this slice holds no claim on it; Sector.getLight() (the third N2608 method) takes the precomputed rotation instead.',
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
    def a(typ, expr, rule, source=PLANET, **extra):
        return backed(typ, source, expr, rule, **extra)

    get_light_normal_inputs = {
        'solar_system_position': a('Vector3', 'solarSystem.position', 'The solar-system position (Planet.java:345-347, `solarSystem.position` in `Tmp.v31.set(solarSystem.position)`; field `solarSystem`, Planet.java:155): the position of the planet\'s solar system, precomputed as a Vector3 -- the live Planet is never carried into the frame.'),
        'position': a('Vector3', '    public Vec3 position = new Vec3();', 'The planet position (Planet.java:47, `public Vec3 position = new Vec3();`): the planet\'s own position, precomputed as a Vector3 -- the live Planet is never carried into the frame.'),
    }
    get_light_normal_outputs = {
        'light_normal': a('Vector3', FORMULA, 'The light normal of this planet (Planet.java:345-347, `return Tmp.v31.set(solarSystem.position).sub(position).nor();`): the normalized direction from the planet position to its solar-system position -- a fresh Vector3 value (Java returns an alias of the static temp Tmp.v31), the zero vector when the two positions coincide.'),
    }
    return get_light_normal_inputs, get_light_normal_outputs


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
    get_light_normal_inputs, get_light_normal_outputs = definitions()

    entries = [
        ('N2608', GET_LIGHT_NORMAL_OWNER, 'source_planet_get_light_normal_state', PLANET, 'mindustry.type.Planet', JAVA_METHOD, get_light_normal_inputs, get_light_normal_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Planet.getLightNormal() state from Planet.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Planet.getLightNormal() state from Planet.java.'))
        all_names.extend(names)

    # The N2608 ledger entry is shared by the eight bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2608', {})
    source_symbols.upsert_source_slice(GODOT, 'N2608', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), PLANET),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Planet'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), GET_LIGHT_NORMAL_OWNER),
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

"""Register Sector.makeRect() (N2663, single).

Sector.makeRect() (Sector.java:255-282) is the
single method of N2663 (batch C8-37 SLOT-C3,
Tier C, MIRROR):
    protected SectorRect makeRect(){
        Vec3[] corners = new Vec3[tile.corners.length];
        for(int i = 0; i < corners.length; i++){
            corners[i] = tile.corners[i].v.cpy().setLength(planet.radius);
        }

        Tmp.v33.setZero();
        for(Vec3 c : corners){
            Tmp.v33.add(c);
        }
        //v33 is now the center of this shape
        Vec3 center = Tmp.v33.scl(1f / corners.length).cpy();
        //radius of circle
        float radius = Tmp.v33.dst(corners[0]) * 0.98f;

        //get plane that these points are on
        plane.set(corners[0], corners[2], corners[4]);

        //relative vectors
        Vec3 planeTop = plane.project(center.cpy().add(0f, 1f, 0f)).sub(center).setLength(radius);
        Vec3 planeRight = plane.project(center.cpy().rotate(Vec3.Y, -4f)).sub(center).setLength(radius);

        //get angle from first corner to top vector
        Vec3 first = corners[1].cpy().sub(center); //first vector relative to center
        float angle = first.angle(planeTop);

        return new SectorRect(radius, center, planeTop, planeRight, angle);
    }
on `public class Sector` (Sector.java:24).
Projects the sector onto a 4-corner square for
use in map gen. Frame (C8-31 SLOT-C3): the frame
supplies the precomputed tile corners
(tile.corners[i].v, unit direction vectors) +
the planet radius; GD scales each corner to the
radius and does the Vec3/plane math itself. The
live Sector, Ptile and Planet are never carried
into the frame. GD home:
SourceContentRegistryRuntimeState.gd (mirror --
the java_source contains "/type/", so the merged
contract mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 80d880d7 (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, "(" terminator), the
decl+return pair (`protected SectorRect
makeRect(){` / `return new SectorRect(radius,
center, planeTop, planeRight, angle);`) is
0-hit in ledger exact_exprs, the registry has
no sibling symbol for this method and the GD
symbol is 0-hit before this slice.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Sector.java'
PROOF = '/root/C08SectorMakeRectProof'
OWNER = 'SourceContentRegistryRuntimeState.source_sector_make_rect_state'
TESTS = [
    'test_c08_sector_make_rect_registration',
    'test_all_c08_sector_make_rect_input_evidence_is_exact',
    'test_sector_make_rect_state',
    'test_reference_graph_and_actual_c08_sector_make_rect',
]
# The slice sources the N2663 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/Sector.java',
]
EXACT_EXPRS = [
    '    protected SectorRect makeRect(){',
    '        Vec3[] corners = new Vec3[tile.corners.length];',
    '            corners[i] = tile.corners[i].v.cpy().setLength(planet.radius);',
    '        Vec3 center = Tmp.v33.scl(1f / corners.length).cpy();',
    '        float radius = Tmp.v33.dst(corners[0]) * 0.98f;',
    '        plane.set(corners[0], corners[2], corners[4]);',
    '        Vec3 planeTop = plane.project(center.cpy().add(0f, 1f, 0f)).sub(center).setLength(radius);',
    '        Vec3 planeRight = plane.project(center.cpy().rotate(Vec3.Y, -4f)).sub(center).setLength(radius);',
    '        Vec3 first = corners[1].cpy().sub(center); //first vector relative to center',
    '        float angle = first.angle(planeTop);',
    '        return new SectorRect(radius, center, planeTop, planeRight, angle);',
    '    public static class SectorRect{',
]
JAVA_METHOD = 'Sector.makeRect()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 7 entries.
DEFERRED = [
    'Sector.makeRect() Windows Godot proof -- debt in GOAL.md section 5: the N2663 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Sector.makeRect() is CLEAN, verified by the main thread (2026-12-10, HEAD 80d880d7): java_method 0-hit (whitespace-normalized, "(" terminator), the decl+return pair is 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-31 SLOT-C3): the frame supplies the precomputed tile corners (tile.corners[i].v, unit direction vectors, Sector.java:256-258) + the planet radius (planet.radius, Sector.java:257); GD scales each corner to the radius (Vec3.setLength) and does the Vec3/plane math itself. The live Sector, Ptile and Planet are never carried into the frame.',
    'TRAP (degrees, not radians): arc Vec3.rotate(Vec3.Y, -4f) takes DEGREES (Vec3.java:437-440) and arc Vec3.angle returns DEGREES (Vec3.java:363-365, angleRad * Mathf.radDeg), while GDScript Vector3.rotated and Vector3.angle_to take/return RADIANS -- the GD port converts with deg_to_rad(-4.0) and rad_to_deg(...) (N2608 precedent).',
    'TRAP (setLength on a zero vector): arc Vec3.setLength2 leaves a zero-length vector unchanged (Vec3.java:602-605); GD normalized() * radius on a zero vector is also the zero vector, so both sides agree. A tile whose corners are exactly coplanar with center+(0,1,0) projecting onto the center would make planeTop the zero vector (and the Java angle NaN via acos); real Ptile corners lie on the sphere, so this never occurs in practice -- the proof uses tilted inputs whose pre-setLength vectors are 0.09-0.43 long.',
    'TRAP (plane orientation): arc Plane.set(p1, p2, p3) computes normal = (p1-p2) x (p2-p3), d = -p1.normal (Plane.java:53-55, extensions/g3d); Godot Plane(p1, p2, p3) computes the same direction ((p2-p1) x (p3-p1) = (p2-p1) x (p3-p2)) -- and Plane.project is invariant to a normal sign flip anyway, since d flips with it.',
    'Mirror (single-method): the N2663 java_source contains "/type/" (Sector.java), so the contract keyed by the single godot_owner mirrors into source_modules/type_api_contracts.json and the N2663 ledger entry mirrors into source_modules/type_slices.json (the N2656 precedent); the merged contract is created by /tmp/merge_n2663.py (for one method the merged key IS the single owner). The GD return is a Dictionary {radius, center, top, right, rotation} whose keys match the SectorRect constructor/fields (radius, center, top, right, rotation -- Sector.java:285-288); the N2653 validator rule (return_type Dictionary/void only) applies.',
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
        'corners': a('Array', '        Vec3[] corners = new Vec3[tile.corners.length];', 'The tile corners (Sector.java:256-258, `tile.corners[i].v`): an Array of precomputed unit direction Vector3s, one per tile corner (6 for a hex tile, 5 for a pentagon); GD scales each to planet_radius (Vec3.setLength, Sector.java:257).'),
        'planet_radius': a('float', '            corners[i] = tile.corners[i].v.cpy().setLength(planet.radius);', 'The planet radius (Sector.java:257, `planet.radius`): the length each corner is scaled to.'),
    }
    method_outputs = {
        'radius': a('float', '        float radius = Tmp.v33.dst(corners[0]) * 0.98f;', 'The rect radius (Sector.java:268): center.dst(corners[0]) * 0.98f.'),
        'center': a('Vector3', '        Vec3 center = Tmp.v33.scl(1f / corners.length).cpy();', 'The rect center (Sector.java:266): the mean of the scaled corners.'),
        'top': a('Vector3', '        Vec3 planeTop = plane.project(center.cpy().add(0f, 1f, 0f)).sub(center).setLength(radius);', 'The rect top vector (Sector.java:274): center+(0,1,0) projected onto the tile plane, minus center, scaled to radius.'),
        'right': a('Vector3', '        Vec3 planeRight = plane.project(center.cpy().rotate(Vec3.Y, -4f)).sub(center).setLength(radius);', 'The rect right vector (Sector.java:275): center rotated -4 degrees about Y, projected onto the tile plane, minus center, scaled to radius.'),
        'rotation': a('float', '        float angle = first.angle(planeTop);', 'The rect rotation in DEGREES (Sector.java:279, `first.angle(planeTop)`; Vec3.angle returns degrees): the angle from corners[1]-center to planeTop. Stored under the SectorRect field name `rotation` (Sector.java:287).'),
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
        ('N2663', OWNER, 'source_sector_make_rect_state', JAVA_FILE, 'mindustry.type.Sector', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Sector.makeRect() state from Sector.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Sector.makeRect() state from Sector.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2663', {})
    source_symbols.upsert_source_slice(GODOT, 'N2663', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Sector'),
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

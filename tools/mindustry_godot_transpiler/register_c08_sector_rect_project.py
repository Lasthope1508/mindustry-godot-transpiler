"""Register SectorRect.project(float, float) (N2608, bundled).

SectorRect.project(float, float) (Sector.java:299-302,
inner class SectorRect, Sector.java:284) is one of
the eight bundled methods of N2608 (batch C8-26
SLOT-A3, Tier A, plan doc §7.3 -- the whole
Planet/Sector/UnitType leftovers bundle bundles into
1 slice number: same GD home, same frame; N2608 ports
getStartSector + getLightNormal + getLight + getSize
+ toString + project + needsBodyOutline +
shieldColor):
    public Vec3 project(float x, float y){
        float nx = (x - 0.5f) * 2f, ny = (y - 0.5f) * 2f;
        return result.set(center).add(right, nx).add(top, ny);
    }
on `public static class SectorRect` (Sector.java:284).
Pure Vec3 math on precomputed values: a normalized
[0, 1] coordinate projected into 3D space as
center + right * nx + top * ny. Five input symbols
(x + y + center + right + top) + one result symbol
(projected). Java returns an alias of the `result`
temp field (Sector.java:286); GD returns a fresh
Vector3 value.

NOT a twin-register: the distinctive body
literals (the nx/ny line + the return line) paired
with the decl `public Vec3 project(float x, float y){`
are 0-hit in ledger exact_exprs (main-thread verified,
both `SectorRect.*` and `Sector.SectorRect.*` java_method
spellings). One slice source for the method itself:
Sector.java.

Bundled-slice note: this script registers ONLY
the SectorRect project. The other seven methods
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
PROOF = '/root/C08SectorRectProjectProof'
PROJECT_OWNER = 'SourceContentRegistryRuntimeState.source_sector_rect_project_state'
TESTS = ['test_c08_sector_rect_project_registration', 'test_all_c08_sector_rect_project_input_evidence_is_exact', 'test_sector_rect_project_state', 'test_reference_graph_and_actual_c08_sector_rect_project']
# The 1 slice source the N2608 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Sector.java',
]
FORMULA = '            return result.set(center).add(right, nx).add(top, ny);'
EXACT_EXPRS = [
    '        public Vec3 project(float x, float y){',
    '            float nx = (x - 0.5f) * 2f, ny = (y - 0.5f) * 2f;',
    FORMULA,
    '    public static class SectorRect{',
]
JAVA_METHOD = 'SectorRect.project(float, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'SectorRect.project(float, float) Windows Godot proof -- debt in GOAL.md section 5: the N2608 proof runs headless on Linux here and waits for a Windows Godot run.',
    'SectorRect.project(float, float) is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `SectorRect.project(float, float)` is 0-hit in both spellings (`SectorRect.*` and `Sector.SectorRect.*`, whitespace-normalized), the decl+return pair (`public Vec3 project(float x, float y){` + `return result.set(center).add(right, nx).add(top, ny);`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_sector_rect_project` symbols before this slice. No GD function computes the SectorRect projection yet.',
    'The other seven Planet/Sector/UnitType methods of the N2608 bundle (Planet.getStartSector(), Planet.getLightNormal(), Sector.getLight(), Sector.getSize(), Sector.toString(), UnitType.needsBodyOutline(), UnitType.shieldColor(Unit)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the SectorRect project.',
    'The frame carries the normalized coordinates x and y (in [0, 1]) and the three final basis vectors (center, right, top, Sector.java:285, `public final Vec3 center, top, right;`) as precomputed values -- the live SectorRect is never carried into the frame. Java returns an alias of the `result` temp field (Sector.java:286); GD returns a fresh Vector3 value. The 0.5f/2f constants are float32 in Java and float64 in GD -- the proof pins ordinary values only (0, 0.25, 0.5, 0.75, 1), all exactly representable, so no epsilon is needed.',
    'SectorRect construction (the SectorRect constructor, Sector.java:288-295) and Sector.makeRect() are NOT ported here and this slice holds no claim on them.',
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

    project_inputs = {
        'x': a('float', '            float nx = (x - 0.5f) * 2f, ny = (y - 0.5f) * 2f;', 'The normalized x coordinate (Sector.java:299-302, `x` in `float nx = (x - 0.5f) * 2f`): a float in [0, 1], precomputed.'),
        'y': a('float', '            float nx = (x - 0.5f) * 2f, ny = (y - 0.5f) * 2f;', 'The normalized y coordinate (Sector.java:299-302, `y` in `ny = (y - 0.5f) * 2f`): a float in [0, 1], precomputed.'),
        'center': a('Vector3', '        public final Vec3 center, top, right;', 'The rect center (Sector.java:285, `public final Vec3 center, top, right;`): the center basis vector, precomputed as a Vector3 -- the live SectorRect is never carried into the frame.'),
        'right': a('Vector3', '        public final Vec3 center, top, right;', 'The rect right vector (Sector.java:285, `public final Vec3 center, top, right;`): the right basis vector, precomputed as a Vector3 -- the live SectorRect is never carried into the frame.'),
        'top': a('Vector3', '        public final Vec3 center, top, right;', 'The rect top vector (Sector.java:285, `public final Vec3 center, top, right;`): the top basis vector, precomputed as a Vector3 -- the live SectorRect is never carried into the frame.'),
    }
    project_outputs = {
        'projected': a('Vector3', FORMULA, 'The projected 3D point (Sector.java:299-302, `return result.set(center).add(right, nx).add(top, ny);`): center + right * ((x - 0.5) * 2) + top * ((y - 0.5) * 2) -- a fresh Vector3 value (Java returns an alias of the `result` temp field).'),
    }
    return project_inputs, project_outputs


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
    project_inputs, project_outputs = definitions()

    entries = [
        ('N2608', PROJECT_OWNER, 'source_sector_rect_project_state', SECTOR, 'mindustry.type.Sector', JAVA_METHOD, project_inputs, project_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SectorRect.project(float, float) state from Sector.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SectorRect.project(float, float) state from Sector.java.'))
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
        godot_owner=_merge_combined(existing.get('godot_owner', ''), PROJECT_OWNER),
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

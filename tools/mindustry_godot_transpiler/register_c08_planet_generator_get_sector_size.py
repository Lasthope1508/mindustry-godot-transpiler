"""PlanetGenerator.getSectorSize(Sector) (N2593, bundled).

PlanetGenerator.getSectorSize(Sector)
(PlanetGenerator.java:177-180) is the third of
the three bundled methods of N2593 (batch C8-23
SLOT-C, the PlanetGenerator base trio: the core
generator functions, opening the way for
BACKUP-D):
    public int getSectorSize(Sector sector){
        int res = (int)(sector.rect.radius * getSizeScl());
        return res % 2 == 0 ? res : res + 1;
    }
on `public abstract class PlanetGenerator extends
BasicGenerator implements HexMesher{`
(PlanetGenerator.java:22). Int math on two
precomputed floats: the sector rect radius
(`SectorRect.radius`, Sector.java:287, `public
final float radius, rotation;`) and the size
scale (the precomputed value of the virtual
getSizeScl()). Two input symbols
(sector_rect_radius, size_scl) + one result
symbol (sector_size).

NOT a twin-register: the body literals `int res
= (int)(sector.rect.radius * getSizeScl());`
and `return res % 2 == 0 ? res : res + 1;` are
0-hit in ledger exact_exprs (main-thread
verified). The decl `public int
getSectorSize(Sector sector){` is 0-hit. One
slice source for the method itself:
core/src/mindustry/maps/generators/PlanetGenerator.java.
The radius input is backed by Sector.java:287
(the N2583 SectorPreset precedent: an input
symbol is backed by the file that declares the
field, not by the method file); the size-scale
input is backed by the getSizeScl() decl in
PlanetGenerator.java (the precomputed value of
that virtual call).

Bundled-slice note: this script registers ONLY
the PlanetGenerator getSectorSize. The other
two methods (allowAcceleratorLanding,
getSizeScl) have their own register scripts and
merge into the SAME N2593 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is
idempotent and order preserving, so the
scripts run in Java order and any single run
leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/PlanetGenerator.java'
SECTOR = 'core/src/mindustry/type/Sector.java'
PROOF = '/root/C08PlanetGeneratorGetSectorSizeProof'
OWNER = 'SourcePlanetGeneratorState.source_planet_generator_get_sector_size_state'
TESTS = ['test_c08_planet_generator_get_sector_size_registration', 'test_all_c08_planet_generator_get_sector_size_input_evidence_is_exact', 'test_planet_generator_get_sector_size_state', 'test_reference_graph_and_actual_c08_planet_generator_get_sector_size']
# The 1 slice source the N2593 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/generators/PlanetGenerator.java',
]
FORMULA = '        return res % 2 == 0 ? res : res + 1;'
EXACT_EXPRS = [
    '    public int getSectorSize(Sector sector){',
    '        int res = (int)(sector.rect.radius * getSizeScl());',
    FORMULA,
    'public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{',
]
JAVA_METHOD = 'PlanetGenerator.getSectorSize(Sector)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'PlanetGenerator.getSectorSize(Sector) Windows Godot proof -- debt in GOAL.md section 5: the N2593 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PlanetGenerator.getSectorSize(Sector) is CLEAN, verified by the main thread (2026-12-06), no twin-register needed: java_method `PlanetGenerator.getSectorSize(Sector)` is 0-hit, the body literals `int res = (int)(sector.rect.radius * getSizeScl());` and `return res % 2 == 0 ? res : res + 1;` are 0-hit in ledger exact_exprs, and the registry has 0 `planet_generator_get_sector_size` symbols before this slice. No GD function computes the PlanetGenerator sector size yet.',
    'The other two PlanetGenerator methods of the N2593 bundle (PlanetGenerator.allowAcceleratorLanding(Sector), PlanetGenerator.getSizeScl()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the PlanetGenerator getSectorSize.',
    'PlanetGenerator.getSectorSize(Sector) takes the size scale as a PRECOMPUTED input because getSizeScl() is virtual (subclass overrides return other values -- C8-23 BACKUP-D); this function does NOT call the GD getSizeScl function (draft C8-23 §3 trap (2)). The Java `(int)` cast truncates toward zero; GD `int()` has the same semantics for the non-negative radii in frame (SectorRect.radius is never negative in practice). The proof pins radius 0 -> 0, an odd truncated product rounding up, and an even truncated product unchanged.',
    'Sector.getSize() (Sector.java:204) calls PlanetGenerator.getSectorSize(Sector) -- a call-site, not a twin; Sector.getSize() is NOT ported here. The N2583 deferred remark "PlanetGenerator.getSizeScl/getSectorSize are live-path, not slots" is a general remark about the generator class, NOT a purity verdict: getSizeScl() returns a constant 3200 and getSectorSize() is int math on precomputed floats (draft C8-23 §0 finding (2)).',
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

    get_sector_size_inputs = {
        'sector_rect_radius': a('float', '        public final float radius, rotation;', 'The sector rect radius (Sector.java:287, `public final float radius, rotation;`): the precomputed radius of the sector rect -- the live Sector/SectorRect is never carried into the frame.', source=SECTOR),
        'size_scl': a('float', '    public float getSizeScl(){', 'The precomputed size scale -- the value the virtual getSizeScl() (PlanetGenerator.java:173) returns for this generator: the base returns 3200, subclass overrides return other values (C8-23 BACKUP-D), so the scale is a precomputed input, never a call into the GD getSizeScl function.'),
    }
    get_sector_size_outputs = {
        'sector_size': a('int', FORMULA, 'The sector size, in tiles (PlanetGenerator.java:177-180, `int res = (int)(sector.rect.radius * getSizeScl()); return res % 2 == 0 ? res : res + 1;`): the truncated radius-times-scale product, rounded up to an even number -- a real int (TYPE_INT).'),
    }
    return get_sector_size_inputs, get_sector_size_outputs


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
    get_sector_size_inputs, get_sector_size_outputs = definitions()

    entries = [
        ('N2593', OWNER, 'source_planet_generator_get_sector_size_state', JAVA_FILE, 'mindustry.maps.generators.PlanetGenerator', JAVA_METHOD, get_sector_size_inputs, get_sector_size_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.getSectorSize(Sector) state from PlanetGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.getSectorSize(Sector) state from PlanetGenerator.java.'))
        all_names.extend(names)

    # The N2593 ledger entry is shared by the three bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2593', {})
    source_symbols.upsert_source_slice(GODOT, 'N2593', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.generators.PlanetGenerator'),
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

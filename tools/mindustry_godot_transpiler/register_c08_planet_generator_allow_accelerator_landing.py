"""PlanetGenerator.allowAcceleratorLanding(Sector) (N2593, bundled).

PlanetGenerator.allowAcceleratorLanding(Sector)
(PlanetGenerator.java:98-100) is the first of
the three bundled methods of N2593 (batch C8-23
SLOT-C, the PlanetGenerator base trio: the core
generator functions, opening the way for
BACKUP-D):
    public boolean allowAcceleratorLanding(Sector sector){
        return sector.planet.allowLaunchToNumbered;
    }
on `public abstract class PlanetGenerator extends
BasicGenerator implements HexMesher{`
(PlanetGenerator.java:22). A field passthrough:
the frame carries the planet flag
`allowLaunchToNumbered` (Planet.java:137,
`public boolean allowLaunchToNumbered = true;`)
as a precomputed bool -- never the live Sector
or Planet. One input symbol
(allow_launch_to_numbered) + one result symbol
(allow_accelerator_landing).

NOT a twin-register: the body literal `return
sector.planet.allowLaunchToNumbered;` is 0-hit
in ledger exact_exprs (main-thread verified).
The decl `public boolean
allowAcceleratorLanding(Sector sector){` is
0-hit. One slice source for the method itself:
core/src/mindustry/maps/generators/PlanetGenerator.java.
The input field is backed by Planet.java:137
(the N2583 SectorPreset precedent: an input
symbol is backed by the file that declares the
field, not by the method file).

Bundled-slice note: this script registers ONLY
the PlanetGenerator allowAcceleratorLanding.
The other two methods (getSizeScl,
getSectorSize) have their own register scripts
and merge into the SAME N2593 ledger entry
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
PLANET = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetGeneratorAllowAcceleratorLandingProof'
OWNER = 'SourcePlanetGeneratorState.source_planet_generator_allow_accelerator_landing_state'
TESTS = ['test_c08_planet_generator_allow_accelerator_landing_registration', 'test_all_c08_planet_generator_allow_accelerator_landing_input_evidence_is_exact', 'test_planet_generator_allow_accelerator_landing_state', 'test_reference_graph_and_actual_c08_planet_generator_allow_accelerator_landing']
# The 1 slice source the N2593 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/generators/PlanetGenerator.java',
]
FORMULA = '        return sector.planet.allowLaunchToNumbered;'
EXACT_EXPRS = [
    '    public boolean allowAcceleratorLanding(Sector sector){',
    FORMULA,
    'public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{',
]
JAVA_METHOD = 'PlanetGenerator.allowAcceleratorLanding(Sector)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'PlanetGenerator.allowAcceleratorLanding(Sector) Windows Godot proof -- debt in GOAL.md section 5: the N2593 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PlanetGenerator.allowAcceleratorLanding(Sector) is CLEAN, verified by the main thread (2026-12-06), no twin-register needed: java_method `PlanetGenerator.allowAcceleratorLanding(Sector)` is 0-hit, the body literal `return sector.planet.allowLaunchToNumbered;` is 0-hit in ledger exact_exprs, and the registry has 0 `planet_generator_allow_accelerator_landing` symbols before this slice. No GD function computes the PlanetGenerator accelerator-landing flag yet.',
    'The other two PlanetGenerator methods of the N2593 bundle (PlanetGenerator.getSizeScl(), PlanetGenerator.getSectorSize(Sector)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the PlanetGenerator allowAcceleratorLanding flag.',
    'PlanetGenerator.allowAcceleratorLanding(Sector) is a field passthrough of the planet flag allowLaunchToNumbered (Planet.java:137) -- the GD function takes the precomputed bool (the N2583 SectorPreset precedent: the input symbol is backed by the declaring file Planet.java, not by PlanetGenerator.java) and never the live Sector or Planet. The proof pins both flag values as a real bool (TYPE_BOOL).',
    'Sector.getSize() (Sector.java:204) calls PlanetGenerator.getSectorSize(Sector) -- a call-site of the third N2593 method, not a twin; Sector.getSize() is NOT ported here.',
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

    allow_accelerator_landing_inputs = {
        'allow_launch_to_numbered': a('bool', '    public boolean allowLaunchToNumbered = true;', 'Whether players are able to land on this planet\'s numbered sectors (Planet.java:137, `public boolean allowLaunchToNumbered = true;`): the precomputed planet flag -- the live Sector or Planet is never carried into the frame.', source=PLANET),
    }
    allow_accelerator_landing_outputs = {
        'allow_accelerator_landing': a('bool', FORMULA, 'Whether to allow landing on the specified procedural sector (PlanetGenerator.java:98-100, `return sector.planet.allowLaunchToNumbered;`): exactly the precomputed planet flag -- a real bool (TYPE_BOOL), not int 1.'),
    }
    return allow_accelerator_landing_inputs, allow_accelerator_landing_outputs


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
    allow_accelerator_landing_inputs, allow_accelerator_landing_outputs = definitions()

    entries = [
        ('N2593', OWNER, 'source_planet_generator_allow_accelerator_landing_state', JAVA_FILE, 'mindustry.maps.generators.PlanetGenerator', JAVA_METHOD, allow_accelerator_landing_inputs, allow_accelerator_landing_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.allowAcceleratorLanding(Sector) state from PlanetGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.allowAcceleratorLanding(Sector) state from PlanetGenerator.java.'))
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

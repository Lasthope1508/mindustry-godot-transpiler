"""SerpuloPlanetGenerator.allowLanding(Sector) (N2629, bundled).

SerpuloPlanetGenerator.allowLanding(Sector) (SerpuloPlanetGenerator.java:96-97) is the fifth of the seven bundled methods of N2629 (batch C8-30,
C8-28 SLOT-A11, Tier A, draft section 4, the whole mixed-singles bundle bundles into 1 slice number: same
frame style, mirror java_source; N2629 ports Liquid.willBoil() + MapLocales.containsProperty(String) + StatusEffect.reactsWith(StatusEffect) + PlanetGenerator.allowLanding(Sector) + SerpuloPlanetGenerator.allowLanding(Sector) + Maps.ShuffleMode.next(Gamemode, Map) + MapPreviewLoader.getDependencies(String, Fi, TextureParameter)):
    public boolean allowLanding(Sector sector){
        return sector.planet.allowLaunchToNumbered && (sector.hasBase() || sector.near().contains(this::allowNumberedLaunch));
on `public class SerpuloPlanetGenerator extends PlanetGenerator{` (SerpuloPlanetGenerator.java). A pure AND/OR over three precomputed bools, with the near branch asking about numbered launches.

Bundled-slice note: this script registers ONLY
the SerpuloPlanetGenerator.allowLanding(Sector). The other six methods have their own register scripts and merge
into the SAME N2629 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java'
PROOF = '/root/C08SerpuloPlanetGeneratorAllowLandingProof'
OWNER = 'SourcePlanetGeneratorState.source_serpulo_planet_generator_allow_landing_state'
TESTS = ['test_c08_serpulo_planet_generator_allow_landing_registration', 'test_all_c08_serpulo_planet_generator_allow_landing_input_evidence_is_exact', 'test_serpulo_planet_generator_allow_landing_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_allow_landing']
# The slice sources the N2629 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java',
]
FORMULA = '        return sector.planet.allowLaunchToNumbered && (sector.hasBase() || sector.near().contains(this::allowNumberedLaunch));'
EXACT_EXPRS = [
    '    public boolean allowLanding(Sector sector){',
    FORMULA,
    'public class SerpuloPlanetGenerator extends PlanetGenerator{',
]
JAVA_METHOD = 'SerpuloPlanetGenerator.allowLanding(Sector)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['SerpuloPlanetGenerator.allowLanding(Sector) Windows Godot proof -- debt in GOAL.md section 5: the N2629 proof runs headless on Linux here and waits for a Windows Godot run.', 'SerpuloPlanetGenerator.allowLanding(Sector) is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `SerpuloPlanetGenerator.allowLanding(Sector)` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_serpulo_planet_generator_allow_landing_state` symbols before this slice. No GD function computes the SerpuloPlanetGenerator landing check yet. NOTE: the draft listed the file as maps/SerpuloPlanetGenerator.java -- the real path is maps/planet/SerpuloPlanetGenerator.java.', 'The other six N2629 methods (Liquid.willBoil(), MapLocales.containsProperty(String), StatusEffect.reactsWith(StatusEffect), PlanetGenerator.allowLanding(Sector), Maps.ShuffleMode.next(Gamemode, Map), MapPreviewLoader.getDependencies(String, Fi, TextureParameter)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the SerpuloPlanetGenerator allowLanding.', 'SerpuloPlanetGenerator.allowLanding(Sector) is a pure AND/OR over three precomputed bools, registered separately from PlanetGenerator.allowLanding (different class, different near branch: this::allowNumberedLaunch, SerpuloPlanetGenerator.java:91). Sector.hasBase is live and NOT ported here (draft C8-28 §4).', 'SerpuloPlanetGenerator.allowNumberedLaunch(Sector) (SerpuloPlanetGenerator.java:91-94) is a different method -- this slice holds no claim on it.']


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

    serpulo_planet_generator_allow_landing_inputs = {
        'allow_launch_to_numbered': a('bool', 'sector.planet.allowLaunchToNumbered', 'Whether the planet allows numbered launches (SerpuloPlanetGenerator.java:97, `sector.planet.allowLaunchToNumbered`): the precomputed planet flag (Planet.java:137) -- never the live Sector or Planet.'),
        'has_base': a('bool', 'sector.hasBase()', 'Whether the sector itself has a base (SerpuloPlanetGenerator.java:97, `sector.hasBase()`): the precomputed live sector state -- Sector.hasBase is live and NOT ported here (draft C8-28 §4).'),
        'any_near_allow_numbered_launch': a('bool', 'sector.near().contains(this::allowNumberedLaunch)', 'Whether any neighbouring sector allows a numbered launch (SerpuloPlanetGenerator.java:97, `sector.near().contains(this::allowNumberedLaunch)`): the precomputed live sector state -- the near() list is never carried in.'),
    }
    serpulo_planet_generator_allow_landing_outputs = {
        'allow_landing': a('bool', '        return sector.planet.allowLaunchToNumbered && (sector.hasBase() || sector.near().contains(this::allowNumberedLaunch));', 'Whether landing is allowed on the sector (SerpuloPlanetGenerator.java:96-97): the flag AND (own base OR any neighbour allowing a numbered launch) -- a real bool (TYPE_BOOL).'),
    }
    return serpulo_planet_generator_allow_landing_inputs, serpulo_planet_generator_allow_landing_outputs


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
    serpulo_planet_generator_allow_landing_inputs, serpulo_planet_generator_allow_landing_outputs = definitions()

    entries = [
        ('N2629', OWNER, 'source_serpulo_planet_generator_allow_landing_state', JAVA_FILE, 'mindustry.maps.planet.SerpuloPlanetGenerator', JAVA_METHOD, serpulo_planet_generator_allow_landing_inputs, serpulo_planet_generator_allow_landing_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SerpuloPlanetGenerator.allowLanding(Sector) state from SerpuloPlanetGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SerpuloPlanetGenerator.allowLanding(Sector) state from SerpuloPlanetGenerator.java.'))
        all_names.extend(names)

    # The N2629 ledger entry is shared by the seven bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2629', {})
    source_symbols.upsert_source_slice(GODOT, 'N2629', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.planet.SerpuloPlanetGenerator'),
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

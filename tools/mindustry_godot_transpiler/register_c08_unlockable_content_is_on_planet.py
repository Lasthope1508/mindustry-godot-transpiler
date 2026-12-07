"""Register UnlockableContent.isOnPlanet(Planet) (N2605, bundled).

UnlockableContent.isOnPlanet(Planet)
(UnlockableContent.java:132-134) is the second
of the four bundled methods of N2605 (batch
C8-25 BACKUP-E, the UnlockableContent quad):
    public boolean isOnPlanet(@Nullable Planet planet){
        return planet == null || planet == Planets.sun || shownPlanets.isEmpty() || shownPlanets.contains(planet);
    }
on `public abstract class UnlockableContent
extends MappableContent`
(UnlockableContent.java:25). A pure four-way OR
over tests the frame carries precomputed as
bools: the planet is null, the planet is the
sun singleton (Planets.sun, Planets.java:29),
the shownPlanets set (UnlockableContent.java:57)
is empty, or the set contains the planet. Four
input symbols (all bool) + one result symbol
(is_on_planet).

NOT a twin-register: the distinctive body
literal is 0-hit in ledger exact_exprs
(main-thread verified). The registry key
`block_environment_buildable.is_on_planet_value`
is an INPUT consumer of another slice (Block),
not a port of this method -- the
`source_unlockable_content_is_on_planet` prefix
is 0-hit before this slice. Slice sources:
UnlockableContent.java (ctype/, NOT type/ --
the bundle is canonical-only, no type mirror)
and Planets.java (the sun singleton evidence).

Bundled-slice note: this script registers ONLY
the UnlockableContent.isOnPlanet method. The
other three methods (isBanned, isHidden,
logicVisible) have their own register scripts
and merge into the SAME N2605 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in Java order
(isBanned 128 -> isOnPlanet 132 -> isHidden
229 -> logicVisible 238) and any single run
leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
UNLOCKABLE_CONTENT = 'core/src/mindustry/ctype/UnlockableContent.java'
PLANETS = 'core/src/mindustry/content/Planets.java'
PROOF = '/root/C08UnlockableContentIsOnPlanetProof'
IS_ON_PLANET_OWNER = 'SourceContentRegistryRuntimeState.source_unlockable_content_is_on_planet_state'
TESTS = ['test_c08_unlockable_content_is_on_planet_registration', 'test_all_c08_unlockable_content_is_on_planet_input_evidence_is_exact', 'test_unlockable_content_is_on_planet_state', 'test_reference_graph_and_actual_c08_unlockable_content_is_on_planet']
# The slice sources the N2605 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/ctype/UnlockableContent.java',
    'core/src/mindustry/content/Planets.java',
]
FORMULA = '        return planet == null || planet == Planets.sun || shownPlanets.isEmpty() || shownPlanets.contains(planet);'
EXACT_EXPRS = [
    '    public boolean isOnPlanet(@Nullable Planet planet){',
    FORMULA,
    'public abstract class UnlockableContent extends MappableContent{',
]
JAVA_METHOD = 'UnlockableContent.isOnPlanet(Planet)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'UnlockableContent.isOnPlanet(Planet) Windows Godot proof -- debt in GOAL.md section 5: the N2605 proof runs headless on Linux here and waits for a Windows Godot run.',
    'UnlockableContent.isOnPlanet(Planet) is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `UnlockableContent.isOnPlanet(Planet)` is 0-hit (whitespace-normalized), the body literal `return planet == null || planet == Planets.sun || shownPlanets.isEmpty() || shownPlanets.contains(planet);` is 0-hit in ledger exact_exprs, and the registry has 0 `source_unlockable_content_is_on_planet` symbols before this slice (the key `block_environment_buildable.is_on_planet_value` is an input consumer of another slice, not a port). No GD function computes the UnlockableContent isOnPlanet test yet.',
    'The other three N2605 methods (UnlockableContent.isBanned(), UnlockableContent.isHidden(), UnlockableContent.logicVisible()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the UnlockableContent isOnPlanet.',
    'The frame carries the four Java tests precomputed as bools (planet presence, the sun identity test, the shownPlanets emptiness, the shownPlanets containment) -- the GD function never sees the live Planet or ObjectSet. The GD body `not planet_present or planet_is_sun or shown_planets_empty or shown_planets_contains_planet` mirrors the Java OR chain exactly (pure bools, no side effects, so short-circuit order is unobservable); the result is a real bool (TYPE_BOOL, not int 1). The proof pins each disjunct alone making the result true and the all-false frame making it false.',
    'Only the four boolean tests of isOnPlanet are modeled here: the database-tab decision that consumes shownPlanets (UnlockableContent.java:53-57 commentary) and the live Planet/ObjectSet objects stay with their own slices -- this slice holds no claim on them.',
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
    def a(typ, expr, rule, source=UNLOCKABLE_CONTENT, **extra):
        return backed(typ, source, expr, rule, **extra)

    is_on_planet_inputs = {
        'planet_present': a('bool', '    public boolean isOnPlanet(@Nullable Planet planet){', 'Whether a planet was passed at all (UnlockableContent.java:132, the `@Nullable Planet planet` parameter): the `planet == null` test, precomputed as a presence bool -- the GD body negates it (`not planet_present`) for the first disjunct.', source=UNLOCKABLE_CONTENT),
        'planet_is_sun': a('bool', '        sun = new Planet("sun", null, 4f){{', 'Whether the planet is the sun singleton (Planets.java:29, `sun = new Planet("sun", null, 4f)`): the `planet == Planets.sun` identity test, precomputed as a bool.', source=PLANETS),
        'shown_planets_empty': a('bool', '    public ObjectSet<Planet> shownPlanets = new ObjectSet<>();', 'Whether the shownPlanets set is empty (UnlockableContent.java:57, `public ObjectSet<Planet> shownPlanets = new ObjectSet<>();`): the `shownPlanets.isEmpty()` test, precomputed as a bool.', source=UNLOCKABLE_CONTENT),
        'shown_planets_contains_planet': a('bool', '    public ObjectSet<Planet> shownPlanets = new ObjectSet<>();', 'Whether the shownPlanets set contains the planet (UnlockableContent.java:57, the same `shownPlanets` field): the `shownPlanets.contains(planet)` test, precomputed as a bool.', source=UNLOCKABLE_CONTENT),
    }
    is_on_planet_outputs = {
        'is_on_planet': a('bool', FORMULA, 'Whether this content belongs on the planet (UnlockableContent.java:132-134): true when the planet is null, is the sun, the shownPlanets set is empty, or the set contains the planet -- a real bool (TYPE_BOOL), not int 1.'),
    }
    return is_on_planet_inputs, is_on_planet_outputs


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
    is_on_planet_inputs, is_on_planet_outputs = definitions()

    entries = [
        ('N2605', IS_ON_PLANET_OWNER, 'source_unlockable_content_is_on_planet_state', UNLOCKABLE_CONTENT, 'mindustry.ctype.UnlockableContent', JAVA_METHOD, is_on_planet_inputs, is_on_planet_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnlockableContent.isOnPlanet(Planet) state from UnlockableContent.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnlockableContent.isOnPlanet(Planet) state from UnlockableContent.java.'))
        all_names.extend(names)

    # The N2605 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2605', {})
    source_symbols.upsert_source_slice(GODOT, 'N2605', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), UNLOCKABLE_CONTENT),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.ctype.UnlockableContent'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), IS_ON_PLANET_OWNER),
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

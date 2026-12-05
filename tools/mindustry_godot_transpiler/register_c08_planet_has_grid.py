"""Register Planet.hasGrid() (N2586, bundled).

Planet.hasGrid() (Planet.java:328-330) is one of
the three bundled methods of N2586 (batch C8-22
SLOT-A, plan doc §7.3 -- the whole Planet trio
bundles into 1 slice number: same GD home, same
frame; N2586 ports hasGrid + isLandable +
visible):
    public boolean hasGrid(){
        return grid != null && generator != null && sectors.size > 0;
    }
on `public class Planet extends UnlockableContent`
(Planet.java:31). A pure conjunction of three
precomputed facts: the grid is present (field
`grid`, Planet.java:49, @Nullable), the generator
is present (field `generator`, Planet.java:51,
@Nullable), and the sector count is positive
(field `sectors`, Planet.java:53). Three input
symbols (grid_present, generator_present,
sectors_size) + one result symbol (has_grid).

NOT a twin-register: the distinctive body
literal `return grid != null && generator != null
&& sectors.size > 0;` is 0-hit in ledger
exact_exprs (main-thread verified). The generic
signature line `public boolean hasGrid(){` is not
quoted by any other slice. One slice source for
the method itself: Planet.java.

Bundled-slice note: this script registers ONLY
the Planet hasGrid. The other two methods
(isLandable, visible) have their own register
scripts and merge into the SAME N2586 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in
Java order and any single run leaves the entry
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
PROOF = '/root/C08PlanetHasGridProof'
HAS_GRID_OWNER = 'SourceContentRegistryRuntimeState.source_planet_has_grid_state'
TESTS = ['test_c08_planet_has_grid_registration', 'test_all_c08_planet_has_grid_input_evidence_is_exact', 'test_planet_has_grid_state', 'test_reference_graph_and_actual_c08_planet_has_grid']
# The 1 slice source the N2586 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Planet.java',
]
FORMULA = '        return grid != null && generator != null && sectors.size > 0;'
EXACT_EXPRS = [
    '    public boolean hasGrid(){',
    FORMULA,
    'public class Planet extends UnlockableContent{',
]
JAVA_METHOD = 'Planet.hasGrid()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Planet.hasGrid() Windows Godot proof -- debt in GOAL.md section 5: the N2586 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Planet.hasGrid() is CLEAN, verified by the main thread (2026-12-05), no twin-register needed: java_method `Planet.hasGrid()` is 0-hit, the body literal `return grid != null && generator != null && sectors.size > 0;` is 0-hit in ledger exact_exprs, and the registry has 0 `planet_has_grid` symbols before this slice. No GD function computes the Planet grid check yet.',
    'The other two Planet methods of the N2586 bundle (Planet.isLandable(), Planet.visible()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Planet hasGrid.',
    'N2582 deferred_exprs call Planet.hasGrid() (with isLandable() and visible()) a "clean spare (draft §7) for later slices" -- that is a spare note, NOT a reservation: N2582 ports only getContentType() and holds no claim on this method. Planet.isHidden() (N2583, same file) is already ported and is a different method (a constant true, not the grid check).',
    'The frame carries the PRESENCE of the two @Nullable fields (grid Planet.java:49, generator Planet.java:51) as bools plus the sector count (sectors Planet.java:53) as a real int -- never the live grid, generator or sectors objects. Missing keys are out of frame (the frame carries a valid planet). The proof pins the full 8-combination truth table: only all three facts true gives true.',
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

    has_grid_inputs = {
        'grid_present': a('bool', '    public @Nullable PlanetGrid grid;', 'Whether the planet grid is present (Planet.java:49, `public @Nullable PlanetGrid grid;`): the presence of the grid field, precomputed as a bool -- the live grid object is never carried into the frame.'),
        'generator_present': a('bool', '    public @Nullable PlanetGenerator generator;', 'Whether the planet generator is present (Planet.java:51, `public @Nullable PlanetGenerator generator;`): the presence of the generator field, precomputed as a bool -- the live generator object is never carried into the frame.'),
        'sectors_size': a('int', '    public Seq<Sector> sectors = new Seq<>();', 'The number of sectors on the planet (Planet.java:53, `public Seq<Sector> sectors = new Seq<>();`): the sector count, precomputed as a real int -- the live sectors Seq is never carried into the frame.'),
    }
    has_grid_outputs = {
        'has_grid': a('bool', FORMULA, 'Whether this planet has a sector grid to select (Planet.java:328-330, `return grid != null && generator != null && sectors.size > 0;`): true exactly when the grid is present AND the generator is present AND the sector count is positive -- a real bool (TYPE_BOOL), not int 1.'),
    }
    return has_grid_inputs, has_grid_outputs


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
    has_grid_inputs, has_grid_outputs = definitions()

    entries = [
        ('N2586', HAS_GRID_OWNER, 'source_planet_has_grid_state', PLANET, 'mindustry.type.Planet', JAVA_METHOD, has_grid_inputs, has_grid_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Planet.hasGrid() state from Planet.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Planet.hasGrid() state from Planet.java.'))
        all_names.extend(names)

    # The N2586 ledger entry is shared by the three bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2586', {})
    source_symbols.upsert_source_slice(GODOT, 'N2586', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), PLANET),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Planet'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), HAS_GRID_OWNER),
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

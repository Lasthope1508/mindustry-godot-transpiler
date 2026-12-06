"""PlanetGenerator.getSizeScl() (N2593, bundled).

PlanetGenerator.getSizeScl() (PlanetGenerator.java:173-175) is the
second of the three bundled methods of N2593
(batch C8-23 SLOT-C, the PlanetGenerator base
trio: the core generator functions, opening the
way for BACKUP-D):
    public float getSizeScl(){
        return 3200;
    }
on `public abstract class PlanetGenerator extends
BasicGenerator implements HexMesher{`
(PlanetGenerator.java:22). A trivial-default
constant: the Java int literal 3200 becomes the
GD float 3200.0. It takes no params, so no
input schema is upserted (the N2486/N2422
zero-param contract precedent:
`source_planet_generator_get_size_scl_state_result`
exists with no `_input` schema). One new
result symbol: size_scl.

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public float
getSizeScl()` (main-thread verified). The body
literal `return 3200;` is 0-hit in ledger
exact_exprs. One slice source for the method
itself: core/src/mindustry/maps/generators/PlanetGenerator.java.

Bundled-slice note: this script registers ONLY
the PlanetGenerator getSizeScl. The other two
methods (allowAcceleratorLanding, getSectorSize)
have their own register scripts and merge into
the SAME N2593 ledger entry (combined
java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N1999 precedent);
the merge is idempotent and order preserving,
so the scripts run in Java order and any single
run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/PlanetGenerator.java'
PROOF = '/root/C08PlanetGeneratorGetSizeSclProof'
OWNER = 'SourcePlanetGeneratorState.source_planet_generator_get_size_scl_state'
TESTS = ['test_c08_planet_generator_get_size_scl_registration', 'test_all_c08_planet_generator_get_size_scl_input_evidence_is_exact', 'test_planet_generator_get_size_scl_state', 'test_reference_graph_and_actual_c08_planet_generator_get_size_scl']
# The 1 slice source the N2593 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/generators/PlanetGenerator.java',
]
FORMULA = '        return 3200;'
EXACT_EXPRS = [
    '    public float getSizeScl(){',
    FORMULA,
    'public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{',
]
JAVA_METHOD = 'PlanetGenerator.getSizeScl()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'PlanetGenerator.getSizeScl() Windows Godot proof -- debt in GOAL.md section 5: the N2593 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PlanetGenerator.getSizeScl() is CLEAN, verified by the main thread (2026-12-06), no twin-register needed: java_method `PlanetGenerator.getSizeScl()` is 0-hit, the body literal `return 3200;` is 0-hit in ledger exact_exprs, and the registry has 0 `planet_generator_get_size_scl` symbols before this slice. No GD function computes the PlanetGenerator size scale yet.',
    'The other two PlanetGenerator methods of the N2593 bundle (PlanetGenerator.allowAcceleratorLanding(Sector), PlanetGenerator.getSectorSize(Sector)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the PlanetGenerator getSizeScl constant.',
    'PlanetGenerator.getSizeScl() is a trivial-default constant (`return 3200;`, a Java int literal -> the GD float 3200.0) -- the GD function takes no params (the N2486/N2422 zero-param precedent) and the proof pins the constant 3200.0 as a real float (TYPE_FLOAT). Do not invent an input for it.',
    'The subclass overrides (ErekirPlanetGenerator.getSizeScl(), TantrosPlanetGenerator.getSizeScl()) are C8-23 BACKUP-D, NOT ported here -- getSectorSize() takes the scale as a precomputed input because getSizeScl() is virtual (draft C8-23 §3 trap (2)).',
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

    # Zero params: PlanetGenerator.getSizeScl() takes no state -- no input schema
    # is registered (the N2486/N2422 precedent) -- an empty keys object fails
    # state-schema validation.
    get_size_scl_inputs = {}
    get_size_scl_outputs = {
        'size_scl': a('float', FORMULA, 'The scaling factor for sector rects (PlanetGenerator.java:173-175, `return 3200;`): the constant 3200 as a GD float 3200.0 -- a real float (TYPE_FLOAT), not int 3200.'),
    }
    return get_size_scl_inputs, get_size_scl_outputs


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
    get_size_scl_inputs, get_size_scl_outputs = definitions()

    entries = [
        ('N2593', OWNER, 'source_planet_generator_get_size_scl_state', JAVA_FILE, 'mindustry.maps.generators.PlanetGenerator', JAVA_METHOD, get_size_scl_inputs, get_size_scl_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.getSizeScl() state from PlanetGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.getSizeScl() state from PlanetGenerator.java.'))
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

"""TantrosPlanetGenerator.getHeight(Vec3) (N2594, bundled).

TantrosPlanetGenerator.getHeight(Vec3) (TantrosPlanetGenerator.java:28-30) is
the fourth of the five bundled methods of
N2594 (batch C8-23 BACKUP-D, the subclass
generator constants: the constant overrides of
the PlanetGenerator base trio):
    public float getHeight(Vec3 position){
        return 0;
    }
on `public class TantrosPlanetGenerator extends
PlanetGenerator{`
(TantrosPlanetGenerator.java:16). A
trivial-default constant: the Java int literal
0 becomes the GD float 0.0. It takes no params,
so no input schema is upserted (the N2486/N2422
zero-param contract precedent:
`source_tantros_planet_generator_get_height_state_result`
exists with no `_input` schema). One new
result symbol: height.

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public float
getHeight(Vec3 position){` together with
`return 0;` (main-thread verified). The decl is
shared with the Erekir/Serpulo getHeight
overrides (Simplex noise via rawHeight, NOT
pure, NOT ported) -- decl-share only (the
N2493 precedent: the decl alone is not a twin,
the pair decides). The body literal `return 0;`
is a GENERIC literal (25 hits). One slice
source for the method itself:
core/src/mindustry/maps/planet/TantrosPlanetGenerator.java.

Bundled-slice note: this script registers ONLY
the TantrosPlanetGenerator getHeight. The other
four methods (Asteroid getSectorSize, Erekir
getSizeScl, Serpulo isEmissive, Tantros
getSizeScl) have their own register scripts and
merge into the SAME N2594 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is
idempotent and order preserving, so the scripts
run in alphabetical class order (and Java order
within Tantros: getHeight 28 before getSizeScl
39) and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/TantrosPlanetGenerator.java'
PROOF = '/root/C08TantrosPlanetGeneratorGetHeightProof'
OWNER = 'SourcePlanetGeneratorState.source_tantros_planet_generator_get_height_state'
TESTS = ['test_c08_tantros_planet_generator_get_height_registration', 'test_all_c08_tantros_planet_generator_get_height_input_evidence_is_exact', 'test_tantros_planet_generator_get_height_state', 'test_reference_graph_and_actual_c08_tantros_planet_generator_get_height']
# The 1 slice source the N2594 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/planet/TantrosPlanetGenerator.java',
]
FORMULA = '        return 0;'
EXACT_EXPRS = [
    '    public float getHeight(Vec3 position){',
    FORMULA,
    'public class TantrosPlanetGenerator extends PlanetGenerator{',
]
JAVA_METHOD = 'TantrosPlanetGenerator.getHeight(Vec3)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'TantrosPlanetGenerator.getHeight(Vec3) Windows Godot proof -- debt in GOAL.md section 5: the N2594 proof runs headless on Linux here and waits for a Windows Godot run.',
    'TantrosPlanetGenerator.getHeight(Vec3) is CLEAN, verified by the main thread (2026-12-06), no twin-register needed: java_method `TantrosPlanetGenerator.getHeight(Vec3)` is 0-hit, the decl `public float getHeight(Vec3 position){` is 0-hit in ledger exact_exprs, and the registry has 0 `tantros_planet_generator_get_height` symbols before this slice. The decl is shared with the Erekir/Serpulo getHeight overrides (Simplex noise via rawHeight, NOT pure) -- decl-share only (the N2493 precedent), the decl+return pair is empty. No GD function computes the TantrosPlanetGenerator height yet.',
    'The other four AsteroidGenerator/Erekir/Serpulo/Tantros methods of the N2594 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the TantrosPlanetGenerator getHeight constant.',
    'TantrosPlanetGenerator.getHeight(Vec3) is a trivial-default constant (`return 0;`, a Java int literal -> the GD float 0.0) -- the GD function takes no params (the N2486/N2422 zero-param precedent) and the proof pins the constant 0.0 as a real float (TYPE_FLOAT). Do not invent an input for it, and do not model the Vec3 position -- the constant needs no frame value.',
    'ErekirPlanetGenerator.getHeight() (ErekirPlanetGenerator.java:37-39) and SerpuloPlanetGenerator.getHeight() (SerpuloPlanetGenerator.java:127-130) are Simplex noise via rawHeight -- NOT pure, NOT ported here (draft C8-23 §4 trap (2) / §6.6). Only Tantros returns the constant 0.',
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

    # Zero params: TantrosPlanetGenerator.getHeight(Vec3) takes no state -- no input schema
    # is registered (the N2486/N2422 precedent) -- an empty keys object fails
    # state-schema validation.
    get_height_inputs = {}
    get_height_outputs = {
        'height': a('float', FORMULA, 'The height at a position (TantrosPlanetGenerator.java:28-30, `return 0;`): the constant 0 as a GD float 0.0 -- a real float (TYPE_FLOAT), not int 0.'),
    }
    return get_height_inputs, get_height_outputs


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
    get_height_inputs, get_height_outputs = definitions()

    entries = [
        ('N2594', OWNER, 'source_tantros_planet_generator_get_height_state', JAVA_FILE, 'mindustry.maps.planet.TantrosPlanetGenerator', JAVA_METHOD, get_height_inputs, get_height_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TantrosPlanetGenerator.getHeight(Vec3) state from TantrosPlanetGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TantrosPlanetGenerator.getHeight(Vec3) state from TantrosPlanetGenerator.java.'))
        all_names.extend(names)

    # The N2594 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2594', {})
    source_symbols.upsert_source_slice(GODOT, 'N2594', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.planet.TantrosPlanetGenerator'),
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

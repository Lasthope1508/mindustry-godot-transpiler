"""Liquid.willBoil() (N2629, bundled).

Liquid.willBoil() (Liquid.java:111-112) is the first of the seven bundled methods of N2629 (batch C8-30,
C8-28 SLOT-A11, Tier A, draft section 4, the whole mixed-singles bundle bundles into 1 slice number: same
frame style, mirror java_source; N2629 ports Liquid.willBoil() + MapLocales.containsProperty(String) + StatusEffect.reactsWith(StatusEffect) + PlanetGenerator.allowLanding(Sector) + SerpuloPlanetGenerator.allowLanding(Sector) + Maps.ShuffleMode.next(Gamemode, Map) + MapPreviewLoader.getDependencies(String, Fi, TextureParameter)):
    public boolean willBoil(){
        return Attribute.heat.env() >= boilPoint;
on `public class Liquid extends UnlockableContent implements Senseable{` (Liquid.java). A pure comparison on two precomputed floats.

Bundled-slice note: this script registers ONLY
the Liquid.willBoil(). The other six methods have their own register scripts and merge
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
JAVA_FILE = 'core/src/mindustry/type/Liquid.java'
PROOF = '/root/C08LiquidWillBoilProof'
OWNER = 'SourceContentRegistryRuntimeState.source_liquid_will_boil_state'
TESTS = ['test_c08_liquid_will_boil_registration', 'test_all_c08_liquid_will_boil_input_evidence_is_exact', 'test_liquid_will_boil_state', 'test_reference_graph_and_actual_c08_liquid_will_boil']
# The slice sources the N2629 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/Liquid.java',
]
FORMULA = '        return Attribute.heat.env() >= boilPoint;'
EXACT_EXPRS = [
    '    public boolean willBoil(){',
    FORMULA,
    'public class Liquid extends UnlockableContent implements Senseable{',
]
JAVA_METHOD = 'Liquid.willBoil()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['Liquid.willBoil() Windows Godot proof -- debt in GOAL.md section 5: the N2629 proof runs headless on Linux here and waits for a Windows Godot run.', 'Liquid.willBoil() is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `Liquid.willBoil()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_liquid_will_boil_state` symbols before this slice. No GD function computes the liquid boil check yet.', 'The other six N2629 methods (MapLocales.containsProperty(String), StatusEffect.reactsWith(StatusEffect), PlanetGenerator.allowLanding(Sector), SerpuloPlanetGenerator.allowLanding(Sector), Maps.ShuffleMode.next(Gamemode, Map), MapPreviewLoader.getDependencies(String, Fi, TextureParameter)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Liquid willBoil.', 'Liquid.willBoil() is a pure comparison on two precomputed floats (heat_env, boil_point): Attribute.heat.env() is a world-gen context attribute, never carried live, and the boil point default is 2f (Liquid.java:62, -1 for some liquids at line 88). TRAP (>=, not >): at exactly the boil point the result is true.', 'Liquid.canExtinguish() (N2587) and Liquid.barColor() (N2587) are separate methods in the same family -- this slice holds no claim on them.']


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

    liquid_will_boil_inputs = {
        'heat_env': a('float', 'Attribute.heat.env()', 'The global heat attribute of the world-gen context (Liquid.java:112, `Attribute.heat.env()`): the precomputed environment heat -- never the live Attribute.'),
        'boil_point': a('float', '    public float boilPoint = 2f;', 'The liquid boil point (Liquid.java:62, `public float boilPoint = 2f;`): the precomputed threshold -- never the live Liquid.'),
    }
    liquid_will_boil_outputs = {
        'will_boil': a('bool', '        return Attribute.heat.env() >= boilPoint;', 'Whether this liquid will boil in this global environment (Liquid.java:111-112, `return Attribute.heat.env() >= boilPoint;`): true at or above the boil point (>=, not >) -- a real bool (TYPE_BOOL).'),
    }
    return liquid_will_boil_inputs, liquid_will_boil_outputs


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
    liquid_will_boil_inputs, liquid_will_boil_outputs = definitions()

    entries = [
        ('N2629', OWNER, 'source_liquid_will_boil_state', JAVA_FILE, 'mindustry.type.Liquid', JAVA_METHOD, liquid_will_boil_inputs, liquid_will_boil_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Liquid.willBoil() state from Liquid.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Liquid.willBoil() state from Liquid.java.'))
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
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Liquid'),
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

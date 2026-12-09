"""StatusEffect.reactsWith(StatusEffect) (N2629, bundled).

StatusEffect.reactsWith(StatusEffect) (StatusEffect.java:211-212) is the third of the seven bundled methods of N2629 (batch C8-30,
C8-28 SLOT-A11, Tier A, draft section 4, the whole mixed-singles bundle bundles into 1 slice number: same
frame style, mirror java_source; N2629 ports Liquid.willBoil() + MapLocales.containsProperty(String) + StatusEffect.reactsWith(StatusEffect) + PlanetGenerator.allowLanding(Sector) + SerpuloPlanetGenerator.allowLanding(Sector) + Maps.ShuffleMode.next(Gamemode, Map) + MapPreviewLoader.getDependencies(String, Fi, TextureParameter)):
    public boolean reactsWith(StatusEffect effect){
        return transitions.containsKey(effect);
on `public class StatusEffect extends UnlockableContent{` (StatusEffect.java). A pure map-membership check on a precomputed bool.

Bundled-slice note: this script registers ONLY
the StatusEffect.reactsWith(StatusEffect). The other six methods have their own register scripts and merge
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
JAVA_FILE = 'core/src/mindustry/type/StatusEffect.java'
PROOF = '/root/C08StatusEffectReactsWithProof'
OWNER = 'SourceContentRegistryRuntimeState.source_status_effect_reacts_with_state'
TESTS = ['test_c08_status_effect_reacts_with_registration', 'test_all_c08_status_effect_reacts_with_input_evidence_is_exact', 'test_status_effect_reacts_with_state', 'test_reference_graph_and_actual_c08_status_effect_reacts_with']
# The slice sources the N2629 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/StatusEffect.java',
]
FORMULA = '        return transitions.containsKey(effect);'
EXACT_EXPRS = [
    '    public boolean reactsWith(StatusEffect effect){',
    FORMULA,
    'public class StatusEffect extends UnlockableContent{',
]
JAVA_METHOD = 'StatusEffect.reactsWith(StatusEffect)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['StatusEffect.reactsWith(StatusEffect) Windows Godot proof -- debt in GOAL.md section 5: the N2629 proof runs headless on Linux here and waits for a Windows Godot run.', 'StatusEffect.reactsWith(StatusEffect) is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `StatusEffect.reactsWith(StatusEffect)` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_status_effect_reacts_with_state` symbols before this slice. No GD function checks status-effect transitions yet.', 'The other six N2629 methods (Liquid.willBoil(), MapLocales.containsProperty(String), PlanetGenerator.allowLanding(Sector), SerpuloPlanetGenerator.allowLanding(Sector), Maps.ShuffleMode.next(Gamemode, Map), MapPreviewLoader.getDependencies(String, Fi, TextureParameter)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the StatusEffect reactsWith.', 'StatusEffect.reactsWith(StatusEffect) is a pure map-membership check on the transitions map (StatusEffect.java:71): the frame carries the membership as a precomputed bool -- never the live StatusEffect, its transition map, or the TransitionHandler. The transition itself (apply/react) is live gameplay, NOT ported here.', 'StatusEffect.getContentType() (N2581), isHidden() (N2583) and toString() (N2584) are separate methods in the same family -- this slice holds no claim on them.']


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

    status_effect_reacts_with_inputs = {
        'has_transition': a('bool', '    protected ObjectMap<StatusEffect, TransitionHandler> transitions = new ObjectMap<>();', 'Whether the transitions map has an entry for the given effect (StatusEffect.java:71, the `transitions` field): the precomputed map membership -- never the live StatusEffect or its transition map.'),
    }
    status_effect_reacts_with_outputs = {
        'reacts_with': a('bool', '        return transitions.containsKey(effect);', 'Whether this effect reacts with the given effect (StatusEffect.java:211-212, `return transitions.containsKey(effect);`): true exactly when a transition is registered -- a real bool (TYPE_BOOL).'),
    }
    return status_effect_reacts_with_inputs, status_effect_reacts_with_outputs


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
    status_effect_reacts_with_inputs, status_effect_reacts_with_outputs = definitions()

    entries = [
        ('N2629', OWNER, 'source_status_effect_reacts_with_state', JAVA_FILE, 'mindustry.type.StatusEffect', JAVA_METHOD, status_effect_reacts_with_inputs, status_effect_reacts_with_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed StatusEffect.reactsWith(StatusEffect) state from StatusEffect.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed StatusEffect.reactsWith(StatusEffect) state from StatusEffect.java.'))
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
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.StatusEffect'),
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

"""CellLiquid.update(Puddle) (N2802, bundled).

CellLiquid.update(Puddle) is one of the six
StatusEffect/CellLiquid/UnitType/TechTree/
Loadouts/Erekir methods of N2802 (research C8-39
SLOT-B7, Tier B, MIRROR -- the bundle java_source
contains /type/ via StatusEffect/CellLiquid/
UnitType).

Frame: entity/chance-value descriptor confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B7, precedent noise/Rand-value N2785-N2787): Mathf.chanceDelta(effectChance) is a chance-value precomputed input, Loadouts readBase64 results are base64 callee-results (precedent N2762), and entity/tile/build legs are descriptor ops in Java order; no live Unit, Puddle, Tile, Drawable or Schematic object is ported.

GD home: SourceContentRegistryRuntimeState.gd. MIRROR: the bundle
java_source contains /type/, so after all six
register scripts run, the merged contract keyed
by the '; '-joined godot_owner of ALL bundle
owners (including the content/ owners) is created
manually (upsert_source_api_contract + shard
rebuild, slices shard before contracts shard) --
it does not auto-generate from this script.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD ff9b7954 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
and prefix forms checked), the decl+body pair
0-hit in every slice's exact_exprs, the registry
has 0 `source_cell_liquid_update_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
CellLiquid.update(Puddle). The other five methods of the bundle
have their own register scripts and merge into
the SAME N2802 ledger entry (combined java_method
/ godot_owner / runtime_proof joined with "; ",
the N1800/N2701 precedent); the merge is
idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/CellLiquid.java'
JAVA_CLASS = 'mindustry.type.CellLiquid'
PROOF = '/root/C08CellLiquidUpdateProof'
OWNER = 'SourceContentRegistryRuntimeState.source_cell_liquid_update_state'
PREFIX = 'source_cell_liquid_update_state'
TESTS = ['test_c08_cell_liquid_update_registration', 'test_all_c08_cell_liquid_update_input_evidence_is_exact', 'test_cell_liquid_update_state', 'test_reference_graph_and_actual_c08_cell_liquid_update']
SLICE_SOURCES = ['core/src/mindustry/type/CellLiquid.java']
EXACT_EXPRS = ['    public void update(Puddle puddle){', '        if(!Vars.state.rules.fire) return;', '            float scaling = Mathf.pow(Mathf.clamp(puddle.amount / maxLiquid), 2f);', '                    tile.build.liquids.remove(spreadTarget, amount * removeScaling);', '                float amountSpread = Math.min(puddle.tile.build.liquids.get(spreadTarget) * spreadConversion, maxSpread * Time.delta) / 2f;', '            if(reacted && this == Liquids.neoplasm){']
JAVA_METHOD = 'CellLiquid.update(Puddle)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['CellLiquid.update(Puddle) Windows Godot proof -- debt in GOAL.md section 5: the N2802 proof runs headless on Linux here and waits for a Windows Godot run.', 'CellLiquid.update(Puddle) is CLEAN, verified FREE-check 6 steps at HEAD ff9b7954 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand and prefix checked), decl+body pair 0-hit in ledger exact_exprs (generic call-lines only: damageContinuousPierce N1256, chanceDelta family, readBase64 decl N2762, old constructor-message evidence quote N2800, ColorMapper.load decl N3001 is a different class), registry 0 source_cell_liquid_update_state symbols (erekir rebalance_bullet sibling is a distinct stem), planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-39 SLOT-B7): Frame: entity/chance-value descriptor confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B7, precedent noise/Rand-value N2785-N2787): Mathf.chanceDelta(effectChance) is a chance-value precomputed input, Loadouts readBase64 results are base64 callee-results (precedent N2762), and entity/tile/build legs are descriptor ops in Java order; no live Unit, Puddle, Tile, Drawable or Schematic object is ported.', "Bundled-slice note: this script registers ONLY CellLiquid.update(Puddle). The six methods of the N2802 bundle (StatusEffect.update(Unit,StatusEntry); CellLiquid.update(Puddle); UnitType.checkEntityMapping(Unit); TechTree.TechNode.icon(); Loadouts.load(); ErekirTechTree.rebalance()) have their own register scripts and merge into the SAME N2802 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2701 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", "GD home: SourceContentRegistryRuntimeState.gd, Java order in its family. MIRROR: bundle java_source contains /type/ (StatusEffect/CellLiquid/UnitType); merged contract keyed by '; '-joined godot_owner of ALL bundle owners including the content/ owners, created manually (upsert_source_api_contract + shard rebuild, slices before contracts).", 'CellLiquid.update(Puddle) live side effects are descriptor ops only; no live entity object is ported.']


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

    method_inputs = {
        'fire': a('bool', '        if(!Vars.state.rules.fire) return;', 'Vars.state.rules.fire gate; false returns before anything.'),
        'spread_target_present': a('bool', '        if(!Vars.state.rules.fire) return;', 'Whether spreadTarget is non-null; null skips the whole body.'),
        'max_spread': a('float', '                float amountSpread = Math.min(puddle.tile.build.liquids.get(spreadTarget) * spreadConversion, maxSpread * Time.delta) / 2f;', 'maxSpread field capping spread amounts.'),
        'spread_conversion': a('float', '                float amountSpread = Math.min(puddle.tile.build.liquids.get(spreadTarget) * spreadConversion, maxSpread * Time.delta) / 2f;', 'spreadConversion multiplier on deposited amounts.'),
        'spread_damage': a('float', '                float amountSpread = Math.min(puddle.tile.build.liquids.get(spreadTarget) * spreadConversion, maxSpread * Time.delta) / 2f;', 'spreadDamage field; zero or negative skips the center leg.'),
        'remove_scaling': a('float', '                    tile.build.liquids.remove(spreadTarget, amount * removeScaling);', 'removeScaling multiplier on corner removes.'),
        'max_liquid': a('float', '            float scaling = Mathf.pow(Mathf.clamp(puddle.amount / maxLiquid), 2f);', 'maxLiquid field scaling the puddle amount.'),
        'delta': a('float', '                float amountSpread = Math.min(puddle.tile.build.liquids.get(spreadTarget) * spreadConversion, maxSpread * Time.delta) / 2f;', 'Time.delta for this tick.'),
        'puddle_amount': a('float', '            float scaling = Mathf.pow(Mathf.clamp(puddle.amount / maxLiquid), 2f);', 'Puddle amount before the update.'),
        'is_neoplasm': a('bool', '            if(reacted && this == Liquids.neoplasm){', 'Whether this == Liquids.neoplasm for the react event.'),
        'corner_neighbors': a('Array', '                    tile.build.liquids.remove(spreadTarget, amount * removeScaling);', 'Geometry.d4c neighbor descriptors in Java order: tile/build/liquids presence and spreadTarget amount.'),
        'center_build': a('Dictionary', '                float amountSpread = Math.min(puddle.tile.build.liquids.get(spreadTarget) * spreadConversion, maxSpread * Time.delta) / 2f;', 'Center tile build descriptor: build/liquids presence and spreadTarget amount.'),
        'cardinal_neighbors': a('Array', '                float amountSpread = Math.min(puddle.tile.build.liquids.get(spreadTarget) * spreadConversion, maxSpread * Time.delta) / 2f;', 'Geometry.d4 neighbor tile presence in Java order.'),
        'nearby_puddles': a('Array', '            if(reacted && this == Liquids.neoplasm){', 'Geometry.d4 nearby puddle descriptors: tile/other presence, spreadTarget identity, other amount.'),
    }
    method_outputs = {
        'ops': a('Array', '    public void update(Puddle puddle){', 'Descriptor ops in Java order: liquids_remove/deposit corners, center deposits, build_damage, other_remove/deposit nearby, event.'),
        'puddle_amount': a('float', '            float scaling = Mathf.pow(Mathf.clamp(puddle.amount / maxLiquid), 2f);', 'Puddle amount after nearby-puddle transfers.'),
        'reacted': a('bool', '            if(reacted && this == Liquids.neoplasm){', 'Whether any spread leg reacted this tick.'),
        'scaling': a('float', '            float scaling = Mathf.pow(Mathf.clamp(puddle.amount / maxLiquid), 2f);', 'Mathf.pow(Mathf.clamp(amount / maxLiquid), 2f) in float32; zero when gated out.'),
    }
    return method_inputs, method_outputs


def verify():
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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2802', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2802', {})
    source_symbols.upsert_source_slice(GODOT, 'N2802', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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

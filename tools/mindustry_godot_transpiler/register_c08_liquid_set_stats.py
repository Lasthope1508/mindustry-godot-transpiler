"""Liquid.setStats() register (N2686, bundled).

Liquid.setStats() (Liquid.java) is one of the four
bundled setStats family + checkStats methods of N2686 (batch C8-42, C8-33
SLOT-B2, Tier B, MIRROR).
Frame (draft C8-33 SLOT-B2): the five liquid fields (explosiveness, flammability, temperature, heatCapacity, viscosity); five unconditional addPercent rows in Java order, raw values stored unconverted.

NOT a twin-register: java_method `Liquid.setStats()` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD 759d367d; only generic
fragments are shared with other methods, and the
decl+body pair decides). One slice source for the method
itself: core/src/mindustry/type/Liquid.java.

Bundled-slice note: this script registers ONLY
Liquid.setStats(). The other three methods of N2686 (Item.setStats(), StatusEffect.setStats(), UnlockableContent.checkStats())
have their own register scripts and merge into the SAME
N2686 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR:
java_source is under /type/, so after all four register
scripts run, the merged contract keyed by the
"; "-joined godot_owner is created manually
(upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not
auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Liquid.java'
PROOF = '/root/C08LiquidSetStatsProof'
OWNER = 'SourceContentRegistryRuntimeState.source_liquid_set_stats_state'
TESTS = ['test_c08_liquid_set_stats_registration', 'test_all_c08_liquid_set_stats_input_evidence_is_exact', 'test_liquid_set_stats_state', 'test_reference_graph_and_actual_c08_liquid_set_stats']
SLICE_SOURCES = ['core/src/mindustry/type/Liquid.java']
EXACT_EXPRS = ['    public void setStats(){', '        stats.addPercent(Stat.explosiveness, explosiveness);', '        stats.addPercent(Stat.flammability, flammability);', '        stats.addPercent(Stat.temperature, temperature);', '        stats.addPercent(Stat.heatCapacity, heatCapacity);', '        stats.addPercent(Stat.viscosity, viscosity);', 'public class Liquid extends UnlockableContent implements Senseable{']
JAVA_METHOD = 'Liquid.setStats()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Liquid.setStats() Windows Godot proof -- debt in GOAL.md section 5: the N2686 proof runs headless on Linux here and waits for a Windows Godot run.', 'Liquid.setStats() is CLEAN, verified at HEAD 759d367d: java_method `Liquid.setStats()` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs (only generic fragments shared with other methods, decl+body pair decides), and the registry has 0 `source_liquid_set_stats` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B2): the five liquid fields (explosiveness, flammability, temperature, heatCapacity, viscosity); five unconditional addPercent rows in Java order, raw values stored unconverted. VOID in Java; GD returns the new state in the Dictionary envelope and never mutates frame inputs.', 'TRAP: zero and negative percent values are all listed raw -- addPercent has no guard and no clamp.', 'The other three methods of the N2686 bundle (Item.setStats(), StatusEffect.setStats(), UnlockableContent.checkStats()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Liquid.setStats().', 'Second of the four N2686 bundled methods; the GD functions sit together after source_cell_liquid_react_state and before source_map_locales_copy_state, in bundle order.', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all four register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'explosiveness': a('float', '        stats.addPercent(Stat.explosiveness, explosiveness);', 'The explosiveness field: listed raw as an addPercent row.'),
        'flammability': a('float', '        stats.addPercent(Stat.flammability, flammability);', 'The flammability field: listed raw as an addPercent row.'),
        'temperature': a('float', '        stats.addPercent(Stat.temperature, temperature);', 'The temperature field: listed raw as an addPercent row.'),
        'heat_capacity': a('float', '        stats.addPercent(Stat.heatCapacity, heatCapacity);', 'The heatCapacity field: listed raw as an addPercent row.'),
        'viscosity': a('float', '        stats.addPercent(Stat.viscosity, viscosity);', 'The viscosity field: listed raw as an addPercent row.'),
    }
    method_outputs = {
        'stats': a('Array', '        stats.addPercent(Stat.explosiveness, explosiveness);', 'The ordered stat entry list [kind, stat, value, unit?] in Java add order.'),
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
        ('N2686', OWNER, 'source_liquid_set_stats', JAVA_FILE, 'mindustry.type.Liquid', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Liquid.setStats() state from Liquid.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Liquid.setStats() state from Liquid.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2686', {})
    source_symbols.upsert_source_slice(GODOT, 'N2686', dict(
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

"""FogControl.data(Team) register (N2718, bundled).

FogControl.data(Team) (core/src/mindustry/game/FogControl.java) is one of the four bundled
methods of N2718 (batch C8-48, C8-35 SLOT-B4, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B4): fog Dictionary frame team_id -> FogData descriptor Dictionary {static_data, read, write} plus fog_present modelling fog == null; returns the stored entry itself (identity) or null in a {data} envelope. A team_id absent from the frame models fog[team.id] == null (same frame convention as getDiscovered N2692).

NOT a twin-register: java_method `FogControl.data(Team)` is 0-hit in the ledger (exact,
shorthand and raw-type forms checked) and every distinctive body line is
0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry
has 0 `source_fog_control_data_state` symbols before this slice (sibling
is_visible_tile keys are a different stem). No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/game/FogControl.java.

Bundled-slice note: this script registers ONLY FogControl.data(Team). The other
three methods of N2718 (FogControl.isVisible(Team, float, float); FogControl.circle(Bits, int, int, int); FogControl.hline(Bits, int, int, int)) have their own register scripts
and merge into the SAME N2718 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.

SLOT-B4 originally also listed Rules.unitCost(Team), but FREE-check at HEAD 0f6b8c60 found it ALREADY PORTED as N2096 (ledger java_method shorthand `unitCost(Team team)`, owner SourceRulesRuntimeState.source_unit_cost_state; body literal also in exact_exprs of N2096/N2097), so it is NOT re-registered here and the slice is FogControl x4. Rules.unitCrashDamage is permanently excluded and is not taken or quoted.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/FogControl.java'
PROOF = '/root/C08FogControlDataProof'
OWNER = 'SourceGameState.source_fog_control_data_state'
TESTS = ['test_c08_fog_control_data_registration', 'test_all_c08_fog_control_data_input_evidence_is_exact', 'test_fog_control_data_state', 'test_reference_graph_and_actual_c08_fog_control_data']
SLICE_SOURCES = ['core/src/mindustry/game/FogControl.java']
EXACT_EXPRS = ['    @Nullable FogData data(Team team){', '        return fog == null || fog[team.id] == null ? null : fog[team.id];', 'public final class FogControl implements CustomChunk{']
JAVA_METHOD = 'FogControl.data(Team)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['FogControl.data(Team) Windows Godot proof -- debt in GOAL.md section 5: the N2718 proof runs headless on Linux here and waits for a Windows Godot run.', 'FogControl.data(Team) is CLEAN, verified at HEAD 0f6b8c60: java_method `FogControl.data(Team)` is 0-hit in the ledger (exact, shorthand and raw-type forms) and every distinctive body line is 0-hit in ledger exact_exprs (generic lines shared with other methods and the class line are decl-share, not twins), so the decl+body pair is clean. No twin-register needed.', 'Frame (C8-35 SLOT-B4): fog Dictionary frame team_id -> FogData descriptor Dictionary {static_data, read, write} plus fog_present modelling fog == null; returns the stored entry itself (identity) or null in a {data} envelope. A team_id absent from the frame models fog[team.id] == null (same frame convention as getDiscovered N2692).', 'The other three methods of the N2718 bundle (FogControl.isVisible(Team, float, float); FogControl.circle(Bits, int, int, int); FogControl.hline(Bits, int, int, int)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY FogControl.data(Team).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2718.', 'SLOT-B4 originally also listed Rules.unitCost(Team), but FREE-check at HEAD 0f6b8c60 found it ALREADY PORTED as N2096 (ledger java_method shorthand `unitCost(Team team)`, owner SourceRulesRuntimeState.source_unit_cost_state; body literal also in exact_exprs of N2096/N2097), so it is NOT re-registered here and the slice is FogControl x4. Rules.unitCrashDamage is permanently excluded and is not taken or quoted.']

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
        'fog': a('Dictionary', '        return fog == null || fog[team.id] == null ? null : fog[team.id];', 'FogData array indexed by team as a Dictionary frame team_id -> FogData descriptor.'),
        'fog_present': a('bool', '        return fog == null || fog[team.id] == null ? null : fog[team.id];', 'False models fog == null, which returns null.'),
        'team_id': a('int', '    @Nullable FogData data(Team team){', 'Team.id index into the fog array.'),
    }
    method_outputs = {
        'data': a('Dictionary', '        return fog == null || fog[team.id] == null ? null : fog[team.id];', 'The stored FogData descriptor itself, or null when fog is null or the team slot is empty.'),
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
        ('N2718', OWNER, 'source_fog_control_data', JAVA_FILE, 'mindustry.game.FogControl', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed FogControl.data(Team) state from FogControl.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed FogControl.data(Team) state from FogControl.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2718', {})
    source_symbols.upsert_source_slice(GODOT, 'N2718', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.FogControl'),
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

"""FogControl.isVisible(Team, float, float) register (N2718, bundled).

FogControl.isVisible(Team, float, float) (core/src/mindustry/game/FogControl.java) is one of the four bundled
methods of N2718 (batch C8-48, C8-35 SLOT-B4, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B4): fog Dictionary frame team_id -> {static_data, read} bool Arrays plus fog_present (same frame as N2692); tile_x/tile_y are the precomputed World.toTile(x)/World.toTile(y) results (World.toTile is a twin via N918 -- its body is NOT ported or quoted here); GD delegates to the already-ported source_fog_control_is_visible_tile_state (N2692) exactly as Java delegates to isVisibleTile.

NOT a twin-register: java_method `FogControl.isVisible(Team, float, float)` is 0-hit in the ledger (exact,
shorthand and raw-type forms checked) and every distinctive body line is
0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry
has 0 `source_fog_control_is_visible_state` symbols before this slice (sibling
is_visible_tile keys are a different stem). No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/game/FogControl.java.

Bundled-slice note: this script registers ONLY FogControl.isVisible(Team, float, float). The other
three methods of N2718 (FogControl.data(Team); FogControl.circle(Bits, int, int, int); FogControl.hline(Bits, int, int, int)) have their own register scripts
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
PROOF = '/root/C08FogControlIsVisibleProof'
OWNER = 'SourceGameState.source_fog_control_is_visible_state'
TESTS = ['test_c08_fog_control_is_visible_registration', 'test_all_c08_fog_control_is_visible_input_evidence_is_exact', 'test_fog_control_is_visible_state', 'test_reference_graph_and_actual_c08_fog_control_is_visible']
SLICE_SOURCES = ['core/src/mindustry/game/FogControl.java']
EXACT_EXPRS = ['    public boolean isVisible(Team team, float x, float y){', '        return isVisibleTile(team, World.toTile(x), World.toTile(y));', 'public final class FogControl implements CustomChunk{']
JAVA_METHOD = 'FogControl.isVisible(Team, float, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['FogControl.isVisible(Team, float, float) Windows Godot proof -- debt in GOAL.md section 5: the N2718 proof runs headless on Linux here and waits for a Windows Godot run.', 'FogControl.isVisible(Team, float, float) is CLEAN, verified at HEAD 0f6b8c60: java_method `FogControl.isVisible(Team, float, float)` is 0-hit in the ledger (exact, shorthand and raw-type forms) and every distinctive body line is 0-hit in ledger exact_exprs (generic lines shared with other methods and the class line are decl-share, not twins), so the decl+body pair is clean. No twin-register needed.', 'Frame (C8-35 SLOT-B4): fog Dictionary frame team_id -> {static_data, read} bool Arrays plus fog_present (same frame as N2692); tile_x/tile_y are the precomputed World.toTile(x)/World.toTile(y) results (World.toTile is a twin via N918 -- its body is NOT ported or quoted here); GD delegates to the already-ported source_fog_control_is_visible_tile_state (N2692) exactly as Java delegates to isVisibleTile.', 'The other three methods of the N2718 bundle (FogControl.data(Team); FogControl.circle(Bits, int, int, int); FogControl.hline(Bits, int, int, int)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY FogControl.isVisible(Team, float, float).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2718.', 'SLOT-B4 originally also listed Rules.unitCost(Team), but FREE-check at HEAD 0f6b8c60 found it ALREADY PORTED as N2096 (ledger java_method shorthand `unitCost(Team team)`, owner SourceRulesRuntimeState.source_unit_cost_state; body literal also in exact_exprs of N2096/N2097), so it is NOT re-registered here and the slice is FogControl x4. Rules.unitCrashDamage is permanently excluded and is not taken or quoted.']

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
        'fog': a('Dictionary', '        return isVisibleTile(team, World.toTile(x), World.toTile(y));', 'FogData array indexed by team as a Dictionary frame team_id -> {static_data, read}.'),
        'fog_present': a('bool', '        return isVisibleTile(team, World.toTile(x), World.toTile(y));', 'False models fog == null, so data(team) inside isVisibleTile returns null.'),
        'team_id': a('int', '    public boolean isVisible(Team team, float x, float y){', 'Team.id index into the fog array.'),
        'team_present': a('bool', '    public boolean isVisible(Team team, float x, float y){', 'False models team == null, which isVisibleTile returns true for.'),
        'team_is_ai': a('bool', '    public boolean isVisible(Team team, float x, float y){', 'Precomputed team.isAI() (twin-pending callee, entered as input bool); AI teams return true.'),
        'rules_fog': a('bool', '        return isVisibleTile(team, World.toTile(x), World.toTile(y));', 'state.rules.fog as read by the isVisibleTile delegate; false returns true.'),
        'ww': a('int', '        return isVisibleTile(team, World.toTile(x), World.toTile(y));', 'World width in tiles, forwarded to the delegate clamp.'),
        'wh': a('int', '        return isVisibleTile(team, World.toTile(x), World.toTile(y));', 'World height in tiles, forwarded to the delegate clamp.'),
        'tile_x': a('int', '        return isVisibleTile(team, World.toTile(x), World.toTile(y));', 'Precomputed World.toTile(x) tile coordinate (toTile twin N918, body not ported).'),
        'tile_y': a('int', '        return isVisibleTile(team, World.toTile(x), World.toTile(y));', 'Precomputed World.toTile(y) tile coordinate (toTile twin N918, body not ported).'),
    }
    method_outputs = {
        'visible': a('bool', '        return isVisibleTile(team, World.toTile(x), World.toTile(y));', 'The isVisibleTile delegate result at the precomputed tile coordinates.'),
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
        ('N2718', OWNER, 'source_fog_control_is_visible', JAVA_FILE, 'mindustry.game.FogControl', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed FogControl.isVisible(Team, float, float) state from FogControl.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed FogControl.isVisible(Team, float, float) state from FogControl.java.'))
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

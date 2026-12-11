"""FogControl.isDiscovered(Team, int, int) register (N2692, bundled).

FogControl.isDiscovered(Team, int, int) (core/src/mindustry/game/FogControl.java) is one of the five bundled
methods of N2692 (batch C8-43, C8-33 SLOT-B5, Tier B, CANONICAL-ONLY).
Frame (draft C8-33 SLOT-B5): fog Dictionary frame team_id -> {static_data, read} bool Arrays plus fog_present; rules_fog/rules_static_fog bools; team_present bool models team == null and team_is_ai is the precomputed team.isAI() (twin-pending callee, not ported); ww/wh world size; bit index x + y * ww with Java bounds check returning false out of bounds; delegates to the same-slice getDiscovered GD function.

NOT a twin-register: java_method `FogControl.isDiscovered(Team, int, int)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_fog_control_is_discovered_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/game/FogControl.java.

Bundled-slice note: this script registers ONLY FogControl.isDiscovered(Team, int, int). The other
four methods of N2692 (FogControl.getDiscovered(Team); FogControl.isVisibleTile(Team, int, int); FogControl.shouldWrite(); FogControl.resetFog()) have their own register scripts
and merge into the SAME N2692 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/FogControl.java'
PROOF = '/root/C08FogControlIsDiscoveredProof'
OWNER = 'SourceGameState.source_fog_control_is_discovered_state'
TESTS = ['test_c08_fog_control_is_discovered_registration', 'test_all_c08_fog_control_is_discovered_input_evidence_is_exact', 'test_fog_control_is_discovered_state', 'test_reference_graph_and_actual_c08_fog_control_is_discovered']
SLICE_SOURCES = ['core/src/mindustry/game/FogControl.java']
EXACT_EXPRS = ['    public boolean isDiscovered(Team team, int x, int y){', '        if(!state.rules.staticFog || !state.rules.fog || team == null || team.isAI()) return true;', '        var data = getDiscovered(team);', '        if(data == null) return false;', '        if(x < 0 || y < 0 || x >= ww || y >= wh) return false;', '        return data.get(x + y * ww);', 'public final class FogControl implements CustomChunk{']
JAVA_METHOD = 'FogControl.isDiscovered(Team, int, int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['FogControl.isDiscovered(Team, int, int) Windows Godot proof -- debt in GOAL.md section 5: the N2692 proof runs headless on Linux here and waits for a Windows Godot run.', 'FogControl.isDiscovered(Team, int, int) is CLEAN, verified at HEAD 90b83bb2: java_method `FogControl.isDiscovered(Team, int, int)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic lines shared with other methods and the class line are decl-share, not twins), so the decl+body pair is clean. The registry has 0 `source_fog_control_is_discovered_state` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B5): fog Dictionary frame team_id -> {static_data, read} bool Arrays plus fog_present; rules_fog/rules_static_fog bools; team_present bool models team == null and team_is_ai is the precomputed team.isAI() (twin-pending callee, not ported); ww/wh world size; bit index x + y * ww with Java bounds check returning false out of bounds; delegates to the same-slice getDiscovered GD function.', 'The other four methods of the N2692 bundle (FogControl.getDiscovered(Team); FogControl.isVisibleTile(Team, int, int); FogControl.shouldWrite(); FogControl.resetFog()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY FogControl.isDiscovered(Team, int, int).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2692.', 'team.isAI() is a twin-pending callee (Team.isAI via earlier slices) and enters only as the precomputed team_is_ai input bool; isVisible(Team, float, float) is not in this slot because it calls the World.toTile twin.']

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
        'fog': a('Dictionary', '        var data = getDiscovered(team);', 'FogData array indexed by team as a Dictionary frame team_id -> {static_data, read}.'),
        'fog_present': a('bool', '        var data = getDiscovered(team);', 'False models fog == null, so getDiscovered returns null.'),
        'team_id': a('int', '    public boolean isDiscovered(Team team, int x, int y){', 'Team.id index into the fog array.'),
        'team_present': a('bool', '        if(!state.rules.staticFog || !state.rules.fog || team == null || team.isAI()) return true;', 'False models team == null, which returns true.'),
        'team_is_ai': a('bool', '        if(!state.rules.staticFog || !state.rules.fog || team == null || team.isAI()) return true;', 'Precomputed team.isAI() (twin-pending callee, entered as input bool); AI teams return true.'),
        'rules_fog': a('bool', '        if(!state.rules.staticFog || !state.rules.fog || team == null || team.isAI()) return true;', 'state.rules.fog; false returns true.'),
        'rules_static_fog': a('bool', '        if(!state.rules.staticFog || !state.rules.fog || team == null || team.isAI()) return true;', 'state.rules.staticFog; false returns true.'),
        'ww': a('int', '        if(x < 0 || y < 0 || x >= ww || y >= wh) return false;', 'World width in tiles.'),
        'wh': a('int', '        if(x < 0 || y < 0 || x >= ww || y >= wh) return false;', 'World height in tiles.'),
        'x': a('int', '    public boolean isDiscovered(Team team, int x, int y){', 'Tile x coordinate.'),
        'y': a('int', '    public boolean isDiscovered(Team team, int x, int y){', 'Tile y coordinate.'),
    }
    method_outputs = {
        'discovered': a('bool', '        return data.get(x + y * ww);', 'True when fog rules are off, team is null/AI, or the static bit at x + y * ww is set; false when data is null or coordinates are out of bounds.'),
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
        ('N2692', OWNER, 'source_fog_control_is_discovered', JAVA_FILE, 'mindustry.game.FogControl', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed FogControl.isDiscovered(Team, int, int) state from FogControl.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed FogControl.isDiscovered(Team, int, int) state from FogControl.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2692', {})
    source_symbols.upsert_source_slice(GODOT, 'N2692', dict(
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

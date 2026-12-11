"""FogControl.getDiscovered(Team) register (N2692, bundled).

FogControl.getDiscovered(Team) (core/src/mindustry/game/FogControl.java) is one of the five bundled
methods of N2692 (batch C8-43, C8-33 SLOT-B5, Tier B, CANONICAL-ONLY).
Frame (draft C8-33 SLOT-B5): fog Dictionary frame team_id -> {static_data: Array[bool], read: Array[bool]} (arc Bits as bool Arrays) plus fog_present bool modelling fog == null; returns the stored static_data Array itself (identity pinned), or null when fog is null or the team entry is missing.

NOT a twin-register: java_method `FogControl.getDiscovered(Team)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_fog_control_get_discovered_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/game/FogControl.java.

Bundled-slice note: this script registers ONLY FogControl.getDiscovered(Team). The other
four methods of N2692 (FogControl.isDiscovered(Team, int, int); FogControl.isVisibleTile(Team, int, int); FogControl.shouldWrite(); FogControl.resetFog()) have their own register scripts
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
PROOF = '/root/C08FogControlGetDiscoveredProof'
OWNER = 'SourceGameState.source_fog_control_get_discovered_state'
TESTS = ['test_c08_fog_control_get_discovered_registration', 'test_all_c08_fog_control_get_discovered_input_evidence_is_exact', 'test_fog_control_get_discovered_state', 'test_reference_graph_and_actual_c08_fog_control_get_discovered']
SLICE_SOURCES = ['core/src/mindustry/game/FogControl.java']
EXACT_EXPRS = ['    public @Nullable Bits getDiscovered(Team team){', '        return fog == null || fog[team.id] == null ? null : fog[team.id].staticData;', 'public final class FogControl implements CustomChunk{']
JAVA_METHOD = 'FogControl.getDiscovered(Team)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['FogControl.getDiscovered(Team) Windows Godot proof -- debt in GOAL.md section 5: the N2692 proof runs headless on Linux here and waits for a Windows Godot run.', 'FogControl.getDiscovered(Team) is CLEAN, verified at HEAD 90b83bb2: java_method `FogControl.getDiscovered(Team)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic lines shared with other methods and the class line are decl-share, not twins), so the decl+body pair is clean. The registry has 0 `source_fog_control_get_discovered_state` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B5): fog Dictionary frame team_id -> {static_data: Array[bool], read: Array[bool]} (arc Bits as bool Arrays) plus fog_present bool modelling fog == null; returns the stored static_data Array itself (identity pinned), or null when fog is null or the team entry is missing.', 'The other four methods of the N2692 bundle (FogControl.isDiscovered(Team, int, int); FogControl.isVisibleTile(Team, int, int); FogControl.shouldWrite(); FogControl.resetFog()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY FogControl.getDiscovered(Team).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2692.', 'team.isAI() is a twin-pending callee (Team.isAI via earlier slices) and enters only as the precomputed team_is_ai input bool; isVisible(Team, float, float) is not in this slot because it calls the World.toTile twin.']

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
        'fog': a('Dictionary', '        return fog == null || fog[team.id] == null ? null : fog[team.id].staticData;', 'FogData array indexed by team as a Dictionary frame team_id -> {static_data, read}; Bits modelled as Array of bool.'),
        'fog_present': a('bool', '        return fog == null || fog[team.id] == null ? null : fog[team.id].staticData;', 'False models fog == null (FogControl.java:101).'),
        'team_id': a('int', '    public @Nullable Bits getDiscovered(Team team){', 'Team.id index into the fog array.'),
    }
    method_outputs = {
        'static_data': a('Variant', '        return fog == null || fog[team.id] == null ? null : fog[team.id].staticData;', 'The stored staticData Bits as Array of bool (identical object), or null when fog or the team entry is null.'),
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
        ('N2692', OWNER, 'source_fog_control_get_discovered', JAVA_FILE, 'mindustry.game.FogControl', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed FogControl.getDiscovered(Team) state from FogControl.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed FogControl.getDiscovered(Team) state from FogControl.java.'))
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

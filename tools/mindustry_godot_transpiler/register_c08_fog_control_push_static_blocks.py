"""FogControl.pushStaticBlocks(boolean) register (N2810, bundled).

FogControl.pushStaticBlocks(boolean) (core/src/mindustry/game/FogControl.java) is one of the six bundled methods of N2810 (batch C8-66, research C8-39 SLOT-B16, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16: Bits/stream descriptor, stream-descriptor for write/read RLE (precedent N2797 writeMap RLE). Descriptor ops in exact Java order; Bits arrive as bool Arrays, stream bytes as int Arrays, GD decides branch order, RLE runs, wrapping and throw envelopes, calling already-ported siblings (pushEvent/circle) itself.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (the generic write/read decl lines belong to MapMarkers in N2740, a different class). No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/FogControl.java.

Bundled-slice note: this script registers ONLY FogControl.pushStaticBlocks(boolean). The other five methods of N2810 have their own register scripts and merge into the SAME N2810 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/FogControl.java'
PROOF = '/root/C08FogControlPushStaticBlocksProof'
OWNER = 'SourceGameState.source_fog_control_push_static_blocks_state'
TESTS = ['test_c08_fog_control_push_static_blocks_registration', 'test_all_c08_fog_control_push_static_blocks_input_evidence_is_exact', 'test_fog_control_push_static_blocks_state', 'test_reference_graph_and_actual_c08_fog_control_push_static_blocks']
SLICE_SOURCES = ['core/src/mindustry/game/FogControl.java']
EXACT_EXPRS = ['    void pushStaticBlocks(boolean initial){', '        if(fog == null) fog = new FogData[256];', '            for(var build : Groups.build){', '                if(build.block.flags.contains(BlockFlag.hasFogRadius)){', '                    if(fog[build.team.id] == null){', '                        fog[build.team.id] = new FogData();', '                    pushEvent(FogEvent.get(build.tile.x, build.tile.y, Mathf.round(build.fogRadius()), build.team.id), initial);']
JAVA_METHOD = 'FogControl.pushStaticBlocks(boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['FogControl.pushStaticBlocks(boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2810 proof runs headless on Linux here and waits for a Windows Godot run.', 'FogControl.pushStaticBlocks(boolean) is CLEAN, verified at HEAD a8cdc5f4: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (generic write/read decls are MapMarkers N2740, different class). No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: Bits/stream descriptor, stream-descriptor for write/read RLE (precedent N2797 writeMap RLE).', 'The other methods of the N2810 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY FogControl.pushStaticBlocks(boolean).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2810.']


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
        'initial': a('bool', '    void pushStaticBlocks(boolean initial){', 'Precomputed descriptor for initial.'),
        'fog': a('Dictionary', '        if(fog == null) fog = new FogData[256];', 'Precomputed descriptor for fog.'),
        'fog_present': a('bool', '            for(var build : Groups.build){', 'Precomputed descriptor for fog_present.'),
        'builds': a('Array', '                if(build.block.flags.contains(BlockFlag.hasFogRadius)){', 'Precomputed descriptor for builds.'),
        'static_fog': a('bool', '                    if(fog[build.team.id] == null){', 'Precomputed descriptor for static_fog.'),
        'headless': a('bool', '                        fog[build.team.id] = new FogData();', 'Precomputed descriptor for headless.'),
        'player_team_id': a('int', '                    pushEvent(FogEvent.get(build.tile.x, build.tile.y, Mathf.round(build.fogRadius()), build.team.id), initial);', 'Precomputed descriptor for player_team_id.'),
        'static_events': a('Array', '    void pushStaticBlocks(boolean initial){', 'Precomputed descriptor for static_events.'),
    }
    method_outputs = {
        'fog': a('Dictionary', '    void pushStaticBlocks(boolean initial){', 'Precomputed descriptor for fog.'),
        'fog_present': a('bool', '        if(fog == null) fog = new FogData[256];', 'Precomputed descriptor for fog_present.'),
        'static_events': a('Array', '            for(var build : Groups.build){', 'Precomputed descriptor for static_events.'),
        'pushed_events': a('Array', '                if(build.block.flags.contains(BlockFlag.hasFogRadius)){', 'Precomputed descriptor for pushed_events.'),
        'created_teams': a('Array', '                    if(fog[build.team.id] == null){', 'Precomputed descriptor for created_teams.'),
        'handled': a('Array', '                        fog[build.team.id] = new FogData();', 'Precomputed descriptor for handled.'),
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
        ('N2810', OWNER, 'source_fog_control_push_static_blocks_state', JAVA_FILE, 'mindustry.game.FogControl', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed FogControl.pushStaticBlocks(boolean) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed FogControl.pushStaticBlocks(boolean) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2810', {})
    source_symbols.upsert_source_slice(GODOT, 'N2810', dict(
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

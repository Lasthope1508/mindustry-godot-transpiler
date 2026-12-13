"""SpawnPathFilter.apply register (N2748, bundled).

SpawnPathFilter.apply(Tiles, GenerateInput) is one of the six bundled GenerateFilter apply family methods of N2748 (batch C8-54, C8-36 SLOT-B13, Tier B, canonical-only).
Frame (draft C8-36 SLOT-B13): Tiles descriptor list plus precomputed Astar path lists indexed [core][spawn] in visited order; GD collects spawns/cores itself, then runs the radius double loop with Structs.inBounds and strict Mathf.within in GD, emitting setBlock ops in exact Java order (duplicates kept). Astar is not ported or quoted.
Main thread CONFIRMED the noise-value precomputed frame at N2748 numbering (draft C8-36 SLOT-B13 condition): the bit-exact noise callee is NOT ported and its body is NOT quoted; the noise value is a precomputed frame input and GD decides the threshold/target/synthetic branches in exact Java order.

NOT a twin-register: java_method `SpawnPathFilter.apply(Tiles, GenerateInput)` is 0-hit in
the ledger (exact, shorthand and raw-type forms) and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD d7d6099f). One slice source
for the method itself: core/src/mindustry/maps/filters/SpawnPathFilter.java.

Bundled-slice note: this script registers ONLY
SpawnPathFilter.apply(Tiles, GenerateInput). The other five methods of N2748 (OreFilter.apply(GenerateInput); NoiseFilter.apply(GenerateInput); TerrainFilter.apply(GenerateInput); SpawnPathFilter.apply(Tiles, GenerateInput); LogicFilter.apply(Tiles, GenerateInput); RandomItemFilter.apply(Tiles, GenerateInput))
have their own register scripts and merge into the SAME
N2748 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. Canonical-only:
bundle java_source contains no /type/, no merged type contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/SpawnPathFilter.java'
JAVA_CLASS = 'mindustry.maps.filters.SpawnPathFilter'
PROOF = '/root/C08SpawnPathFilterApplyProof'
OWNER = 'SourceGenerateFilterState.source_spawn_path_filter_apply_state'
PREFIX = 'source_spawn_path_filter_apply'
TESTS = ['test_c08_spawn_path_filter_apply_registration', 'test_all_c08_spawn_path_filter_apply_input_evidence_is_exact', 'test_spawn_path_filter_apply_state', 'test_reference_graph_and_actual_c08_spawn_path_filter_apply']
SLICE_SOURCES = ['core/src/mindustry/maps/filters/SpawnPathFilter.java']
EXACT_EXPRS = ['    public void apply(Tiles tiles, GenerateInput in){', '        var cores = new Seq<Tile>();', '        var spawns = new Seq<Tile>();', '            if(tile.overlay() == Blocks.spawn){', '                spawns.add(tile);', '            if(tile.block() instanceof CoreBlock && tile.team() != Vars.state.rules.waveTeam){', '                cores.add(tile);', '        for(var core : cores){', '            for(var spawn : spawns){', '                var path = Astar.pathfind(core.x, core.y, spawn.x, spawn.y, t -> t.solid() ? 100 : 1, Astar.manhattan, tile -> !tile.floor().isDeep());', '                for(var tile : path){', '                    for(int x = -radius; x <= radius; x++){', '                        for(int y = -radius; y <= radius; y++){', '                            int wx = tile.x + x, wy = tile.y + y;', '                            if(Structs.inBounds(wx, wy, world.width(), world.height()) && Mathf.within(x, y, radius)){', '                                Tile other = tiles.getn(wx, wy);', '                                if(!other.synthetic()){', '                                    other.setBlock(block);']
JAVA_METHOD = 'SpawnPathFilter.apply(Tiles, GenerateInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SpawnPathFilter.apply(Tiles, GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2748 proof runs headless on Linux here and waits for a Windows Godot run.', 'SpawnPathFilter.apply(Tiles, GenerateInput) is CLEAN, verified at HEAD d7d6099f: java_method `SpawnPathFilter.apply(Tiles, GenerateInput)` is 0-hit in the ledger (exact, shorthand and raw-type forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_spawn_path_filter_apply` symbols before this slice. No twin-register needed. DistortFilter.apply (twin via N2670) is NOT in this slot.', 'Main thread CONFIRMED the noise-value precomputed frame at N2748 numbering (draft C8-36 SLOT-B13 condition): the bit-exact noise callee is NOT ported and its body is NOT quoted; the noise value is a precomputed frame input and GD decides the threshold/target/synthetic branches in exact Java order.', 'Frame (C8-36 SLOT-B13): Tiles descriptor list plus precomputed Astar path lists indexed [core][spawn] in visited order; GD collects spawns/cores itself, then runs the radius double loop with Structs.inBounds and strict Mathf.within in GD, emitting setBlock ops in exact Java order (duplicates kept). Astar is not ported or quoted. GD returns the result in the Dictionary envelope and never mutates frame inputs. Stem by home convention source_spawn_path_filter_apply (draft stem spawn_path_filter_apply), home SourceGenerateFilterState.gd, appended after the N2670 apply family in draft order.', 'TRAP (strict within + duplicates): Mathf.within(x, y, radius) is dist2 < radius2 strict, so the axis cells at exactly radius are excluded; and Java calls setBlock repeatedly for overlapping path circles, so the ops list keeps duplicates in order. Wave-team cores are excluded from cores but spawn overlays are collected regardless of team.', 'The other five methods of the N2748 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY SpawnPathFilter.apply(Tiles, GenerateInput).', 'Canonical-only: bundle java_source (maps/filters) contains no /type/, so no merged contract is hand-added to the type JSONs.']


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
        'tiles': a('Array', '        for(Tile tile : tiles){', 'Tiles descriptors {x, y, overlay, is_core, team_is_wave} in iteration order; is_core is the precomputed instanceof CoreBlock test, team_is_wave the waveTeam comparison.'),
        'paths': a('Array', '                var path = Astar.pathfind(core.x, core.y, spawn.x, spawn.y, t -> t.solid() ? 100 : 1, Astar.manhattan, tile -> !tile.floor().isDeep());', 'Precomputed Astar path point lists indexed [core_index][spawn_index] in GD-collected visited order; each path is a list of {x, y}. Astar is not ported or quoted.'),
        'grid': a('Dictionary', '                                Tile other = tiles.getn(wx, wy);', "Tile lookup keyed 'x,y' with {synthetic} for the setBlock guard."),
        'radius': a('int', '                    for(int x = -radius; x <= radius; x++){', 'Filter radius field; loop bounds and strict within radius.'),
        'block': a('String', '                                    other.setBlock(block);', 'Filter wall block name passed to setBlock.'),
        'width': a('int', '                            if(Structs.inBounds(wx, wy, world.width(), world.height()) && Mathf.within(x, y, radius)){', 'World width for Structs.inBounds.'),
        'height': a('int', '                            if(Structs.inBounds(wx, wy, world.width(), world.height()) && Mathf.within(x, y, radius)){', 'World height for Structs.inBounds.'),
    }
    method_outputs = {
        'cores': a('Array', '                cores.add(tile);', 'Collected core positions [x, y] in visited order (wave-team cores excluded).'),
        'spawns': a('Array', '                spawns.add(tile);', 'Collected spawn positions [x, y] in visited order.'),
        'ops': a('Array', '                                    other.setBlock(block);', 'setBlock ops [wx, wy, block] in exact Java call order, duplicates kept.'),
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
        ('N2748', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2748', {})
    source_symbols.upsert_source_slice(GODOT, 'N2748', dict(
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

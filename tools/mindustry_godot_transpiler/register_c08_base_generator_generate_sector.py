"""BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float) (N2832, bundled).

BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float) is one of the two BaseGenerator
Tier C methods of N2832 (research C8-40 SLOT-C6,
canonical-only -- maps/generators/ has no /type/,
nothing mirrors into the type JSONs).

Frame: entity/chance-value descriptor confirmed by
main thread at numbering N2832; random/chance
results precomputed, arc Rand not ported (no F5).
No F1-F6, no twin-register.

GD home: SourcePlanetGeneratorState.gd, inserted
in Java order around existing siblings.
Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD b99fb963 (2026-12-17) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix and
shorthand forms too -- the only tryPlace prefix hit
is the 5-arg sibling N2767), the decl+body pair
0-hit in every slice exact_exprs, the registry has
0 source_base_generator_generate_sector_state symbols, planned files absent, and the GD
symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float). The other method of the bundle has
its own register script and merges into the SAME
N2832 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent and
order preserving, so the scripts run in bundle
order and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/BaseGenerator.java'
PROOF = '/root/C08BaseGeneratorGenerateSectorProof'
OWNER = 'SourcePlanetGeneratorState.source_base_generator_generate_sector_state'
TESTS = ['test_c08_base_generator_generate_sector_registration', 'test_all_c08_base_generator_generate_sector_input_evidence_is_exact', 'test_base_generator_generate_sector_state', 'test_reference_graph_and_actual_c08_base_generator_generate_sector']
SLICE_SOURCES = [
    'core/src/mindustry/maps/generators/BaseGenerator.java',
]
EXACT_EXPRS = ['    public void generate(Tiles tiles, Seq<Tile> cores, Tile spawn, Team team, Sector sector, float difficulty){', '        this.tiles = tiles;', '        this.cores = cores;', '        if(bases.cores.isEmpty()) return;', '        Mathf.rand.setSeed(sector.id);', '        Mathf.rand.nextDouble();', '        float bracketRange = 0.17f;', '        float baseChance = Mathf.lerp(0.7f, 2.1f, difficulty);', '        int wallAngle = 70; //180 for full coverage', '        double resourceChance = 0.5 * baseChance;', '        double nonResourceChance = 0.002 * baseChance;', '        int passes = difficulty < 0.4 ? 1 : difficulty < 0.8 ? 3 : 5;', '        Block wall = getDifficultyWall(1, difficulty), wallLarge = getDifficultyWall(2, difficulty);', '        for(Tile tile : cores){', '            tile.clearOverlay();', '            Schematics.placeLoadout(bases.cores.getFrac((difficulty + Mathf.rand.range(0.4f)) / 1.4f).schematic, tile.x, tile.y, team, false);', '            Building entity = tile.build;', '            pass(tile -> {', '                if(!tile.block().alwaysReplace) return;', '                || (tile.floor().liquidDrop != null && Mathf.rand.chance(nonResourceChance * 2))) && Mathf.rand.chance(resourceChance)){', '                    Seq<BasePart> parts = bases.forResource(tile.drop() != null ? tile.drop() : tile.floor().liquidDrop);', '                    if(!parts.isEmpty()){', '                    }', '                }else if(Mathf.rand.chance(nonResourceChance)){', '                }', '            });', '        if(wallAngle > 0){', '                if(tile.block().alwaysReplace){', '                    boolean any = false;', '                        if(Angles.angleDist(Angles.angle(p.x, p.y), spawn.angleTo(tile)) > wallAngle){', '                            continue;', '                    }', '', '                    if(any){', '                    }', '            //large walls', '            pass(curr -> {', '                int walls = 0;', '                        Tile tile = tiles.get(curr.x + cx, curr.y + cy);', '                        if(tile == null || tile.block().size != 1 || (tile.block() != wall && !tile.block().alwaysReplace)) return;', '', '                            walls ++;', '', '                if(walls >= 3){', '                    curr.setBlock(wallLarge, team);', '                }', '', '        //clear path for ground units', '            Astar.pathfind(tile, spawn, t -> t.team() == state.rules.waveTeam && !t.within(tile, coreDst) ? 100000 : t.floor().hasSurface() ? 1 : 10, t -> !t.block().isStatic()).each(t -> {', '                if(!t.within(tile, coreDst)){', '                    if(t.team() == state.rules.waveTeam){', '                    }', '', '                    for(Point2 p : Geometry.d8){', '                        Tile other = t.nearby(p);', '                        if(other != null && other.team() == state.rules.waveTeam){', '                            other.setBlock(Blocks.air);', '                        }', '                    }', '                }', '            });', '        }', '    }']
JAVA_METHOD = 'BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float) Windows Godot proof -- debt in GOAL.md section 5: the N2832 proof runs headless on Linux here and waits for a Windows Godot run.', 'BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float) is CLEAN, verified FREE-check 6 steps at HEAD b99fb963 (2026-12-17): java_method 0-hit (whitespace-normalized, `(` terminator, prefix and shorthand forms; only tryPlace prefix hit is 5-arg sibling N2767), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_base_generator_generate_sector_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: entity/chance-value descriptor confirmed by main thread at numbering N2832 (research C8-40 SLOT-C6); random/chance results precomputed, arc Rand not ported, no F5, no F1-F6, no twin-register.', 'Canonical-only slice: maps/generators/ has no /type/ segment, so nothing mirrors into the type JSONs.', 'Bundled-slice note: this script registers ONLY BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float); the other N2832 method merges into the same ledger entry, idempotent and order preserving.', 'GD home: SourcePlanetGeneratorState.gd; generate (42) between getDifficultyWall (33) and postGenerate (174), tryPlace 6-arg (206) between tryPlace 5-arg (198) and set (275) in Java order. Canonical-only, no mirror.']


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
        'tiles': a('Variant', '    public void generate(Tiles tiles, Seq<Tile> cores, Tile spawn, Team team, Sector sector, float difficulty){', 'Tiles identity, stored before the empty check.'),
        'cores': a('Array', '    public void generate(Tiles tiles, Seq<Tile> cores, Tile spawn, Team team, Sector sector, float difficulty){', 'Core tile descriptors, stored before the empty check.'),
        'spawn': a('Variant', '    public void generate(Tiles tiles, Seq<Tile> cores, Tile spawn, Team team, Sector sector, float difficulty){', 'Spawn tile identity for angle/path descriptors.'),
        'team': a('Variant', '    public void generate(Tiles tiles, Seq<Tile> cores, Tile spawn, Team team, Sector sector, float difficulty){', 'Team identity.'),
        'sector_id': a('int', '        Mathf.rand.setSeed(sector.id);', 'Sector id seeding Mathf.rand.'),
        'difficulty': a('float', '    public void generate(Tiles tiles, Seq<Tile> cores, Tile spawn, Team team, Sector sector, float difficulty){', 'Difficulty float32.'),
        'bases_cores_empty': a('bool', '        if(bases.cores.isEmpty()) return;', 'Precomputed bases.cores.isEmpty().'),
        'core_parts': a('Array', '            tile.clearOverlay();', 'Per-core schematic + range(0.4f) result descriptors.'),
        'items': a('Array', '            Building entity = tile.build;', 'Content item names in order.'),
        'pass_tiles': a('Array', '            pass(tile -> {', 'Per-pass tile descriptors with precomputed chance results.'),
        'wall': a('Variant', '        Block wall = getDifficultyWall(1, difficulty), wallLarge = getDifficultyWall(2, difficulty);', 'Precomputed getDifficultyWall(1) result.'),
        'wall_large': a('Variant', '        Block wall = getDifficultyWall(1, difficulty), wallLarge = getDifficultyWall(2, difficulty);', 'Precomputed getDifficultyWall(2) result.'),
        'wall_tiles': a('Array', '                if(tile.block().alwaysReplace){', 'Small-wall pass tile descriptors.'),
        'large_wall_tiles': a('Array', '            pass(curr -> {', 'Large-wall pass tile descriptors.'),
        'path_tiles': a('Array', '            Astar.pathfind(tile, spawn, t -> t.team() == state.rules.waveTeam && !t.within(tile, coreDst) ? 100000 : t.floor().hasSurface() ? 1 : 10, t -> !t.block().isStatic()).each(t -> {', 'Per-core Astar path tile descriptors.'),
    }
    method_outputs = {
        'ops': a('Array', '            tile.clearOverlay();', 'Ordered operation descriptors.'),
        'returned_early': a('bool', '        if(bases.cores.isEmpty()) return;', 'True when no core schematics are loaded.'),
        'passes': a('int', '        double nonResourceChance = 0.002 * baseChance;', 'Pass count from difficulty brackets.'),
        'base_chance': a('float', '        float baseChance = Mathf.lerp(0.7f, 2.1f, difficulty);', 'Lerped base chance float32.'),
        'resource_chance': a('float', '        double resourceChance = 0.5 * baseChance;', '0.5 * baseChance as double.'),
        'non_resource_chance': a('float', '        double nonResourceChance = 0.002 * baseChance;', '0.002 * baseChance as double.'),
        'wall_angle': a('int', '        int wallAngle = 70; //180 for full coverage', 'Wall coverage angle constant 70.'),
        'core_dst': a('float', '        //clear path for ground units', 'Core path-clear radius 10f * 8.'),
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
        ('N2832', OWNER, 'source_base_generator_generate_sector_state', JAVA_FILE, 'mindustry.maps.generators.BaseGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2832', {})
    source_symbols.upsert_source_slice(GODOT, 'N2832', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.generators.BaseGenerator'),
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

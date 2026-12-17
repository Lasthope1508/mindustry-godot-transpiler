"""BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2) (N2832, bundled).

BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2) is one of the two BaseGenerator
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
0 source_base_generator_try_place_cons_state symbols, planned files absent, and the GD
symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2). The other method of the bundle has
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
PROOF = '/root/C08BaseGeneratorTryPlaceConsProof'
OWNER = 'SourcePlanetGeneratorState.source_base_generator_try_place_cons_state'
TESTS = ['test_c08_base_generator_try_place_cons_registration', 'test_all_c08_base_generator_try_place_cons_input_evidence_is_exact', 'test_base_generator_try_place_cons_state', 'test_reference_graph_and_actual_c08_base_generator_try_place_cons']
SLICE_SOURCES = [
    'core/src/mindustry/maps/generators/BaseGenerator.java',
]
EXACT_EXPRS = ['    public static boolean tryPlace(BasePart part, int x, int y, Team team, Rand random, @Nullable Intc2 posc){', '        int rotation = random.range(2);', '        axis.set((int)(part.schematic.width / 2f), (int)(part.schematic.height / 2f));', '        Schematic result = Schematics.rotate(part.schematic, rotation);', '        rotator.set(part.centerX, part.centerY).rotateAround(axis, rotation * 90);', '        int cx = x - (int)rotator.x;', '        int cy = y - (int)rotator.y;', '        if(!insanity){', '            for(Stile tile : result.tiles){', '                int realX = tile.x + cx, realY = tile.y + cy;', '                if(isTaken(tile.block, realX, realY) || (tile.block == Blocks.oilExtractor && tile.block.sumAttribute(Attribute.oil, realX, realY) <= 0.001f)){', '                    return false;', '        for(Stile tile : result.tiles){', '            int realX = tile.x + cx, realY = tile.y + cy;', '            if(posc != null){', '                posc.get(realX, realY);', '            }', '        }', '            for(Stile tile : result.tiles){', '                if(tile.block instanceof Drill && (!insanity || !isTaken(tile.block, tile.x + cx, tile.y + cy))){', '', '                    tile.block.iterateTaken(tile.x + cx, tile.y + cy, (ex, ey) -> {', '                        Tile placed = world.tiles.get(ex, ey);', '', '                        if(placed == null) return;', '', '                        if(placed.floor().hasSurface()){', '                            set(placed, item);', '                        }', '', '                        Tile rand = world.tiles.getc(ex + random.range(1), ey + random.range(1));', '                        if(rand.floor().hasSurface()){', '                            //random ores nearby to make it look more natural', '                            set(rand, item);', '                        }', '                    });', '                }', '            }', '        }', '', '        Schematics.place(result, cx + result.width/2, cy + result.height/2, team, false);', '', '        if(part.required instanceof Item item){', '', '                    var build = world.build(tile.x + cx, tile.y + cy);', '', '                    if(build != null && build.block == tile.block){', '                        build.items.add(item, build.block.itemCapacity);', '                    }', '                }', '            }', '        }', '', '        return true;', '    }']
JAVA_METHOD = 'BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2) Windows Godot proof -- debt in GOAL.md section 5: the N2832 proof runs headless on Linux here and waits for a Windows Godot run.', 'BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2) is CLEAN, verified FREE-check 6 steps at HEAD b99fb963 (2026-12-17): java_method 0-hit (whitespace-normalized, `(` terminator, prefix and shorthand forms; only tryPlace prefix hit is 5-arg sibling N2767), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_base_generator_try_place_cons_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: entity/chance-value descriptor confirmed by main thread at numbering N2832 (research C8-40 SLOT-C6); random/chance results precomputed, arc Rand not ported, no F5, no F1-F6, no twin-register.', 'Canonical-only slice: maps/generators/ has no /type/ segment, so nothing mirrors into the type JSONs.', 'Bundled-slice note: this script registers ONLY BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2); the other N2832 method merges into the same ledger entry, idempotent and order preserving.', 'GD home: SourcePlanetGeneratorState.gd; generate (42) between getDifficultyWall (33) and postGenerate (174), tryPlace 6-arg (206) between tryPlace 5-arg (198) and set (275) in Java order. Canonical-only, no mirror.']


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
        'part': a('Dictionary', '    public static boolean tryPlace(BasePart part, int x, int y, Team team, Rand random, @Nullable Intc2 posc){', 'BasePart descriptor: schematic dims/identity, center, required item.'),
        'x': a('int', '    public static boolean tryPlace(BasePart part, int x, int y, Team team, Rand random, @Nullable Intc2 posc){', 'Placement x.'),
        'y': a('int', '    public static boolean tryPlace(BasePart part, int x, int y, Team team, Rand random, @Nullable Intc2 posc){', 'Placement y.'),
        'team': a('Variant', '    public static boolean tryPlace(BasePart part, int x, int y, Team team, Rand random, @Nullable Intc2 posc){', 'Team identity.'),
        'rotation': a('int', '        int rotation = random.range(2);', 'Precomputed random.range(2) result.'),
        'result_tiles': a('Array', '            for(Stile tile : result.tiles){', 'Rotated schematic tile descriptors with precomputed isTaken/oil/drill data.'),
        'insanity': a('bool', '        if(!insanity){', 'Static insanity flag descriptor.'),
        'posc_present': a('bool', '                posc.get(realX, realY);', 'Whether the position consumer is non-null.'),
    }
    method_outputs = {
        'ops': a('Array', '        Schematic result = Schematics.rotate(part.schematic, rotation);', 'Ordered operation descriptors.'),
        'result': a('bool', '    }', 'Placement success.'),
        'cx': a('int', '        int cx = x - (int)rotator.x;', 'Bottom-left schematic corner x.'),
        'cy': a('int', '        int cy = y - (int)rotator.y;', 'Bottom-left schematic corner y.'),
        'rotation': a('int', '        int rotation = random.range(2);', 'Rotation passthrough.'),
        'axis': a('Array', '        axis.set((int)(part.schematic.width / 2f), (int)(part.schematic.height / 2f));', 'Truncated half-size axis.'),
        'rotator': a('Array', '        rotator.set(part.centerX, part.centerY).rotateAround(axis, rotation * 90);', 'Rotated center descriptor.'),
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
        ('N2832', OWNER, 'source_base_generator_try_place_cons_state', JAVA_FILE, 'mindustry.maps.generators.BaseGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2) state.'))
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

"""SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) (N2833, bundled).

SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) is one of the six methods of N2833 (research C8-40 SLOT-B15, Tier B, canonical-only -- no /type/ source in this bundle, nothing mirrors into the type JSONs).

Frame (research C8-40 SLOT-B15): noise/chance-value descriptor confirmed by main thread at numbering N2833; noise/Rand values precomputed, no noise/Rand bit-exact port; no F1-F6, no twin-register.

FREE-check 6 steps at HEAD 744cf50f (2026-12-17): java_method full-form + prefix + bare shorthand (getEmissiveColor/join/connect/joinLiquid/connectLiquid/generate) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2833 free. No twin; SerpuloPlanetGenerator.getColor(Vec3, Color) twin via N2787 is a different method and is NOT slotted here.

Bundled-slice note: the six N2833 methods (SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color), SerpuloPlanetGenerator.Room.join(int, int, int, int), SerpuloPlanetGenerator.Room.connect(Room), SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int), SerpuloPlanetGenerator.Room.connectLiquid(Room), AsteroidGenerator.generate()) have their own register scripts merging into the SAME N2833 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.

GD home per draft stem: SourcePlanetGeneratorState.gd (getEmissiveColor between getHeight and genTile, Room join/connect/joinLiquid/connectLiquid after Serpulo noise before Tantros block, AsteroidGenerator.generate after asteroid before getSectorSize). Room is a local class inside SerpuloPlanetGenerator.generate, java_method uses the Room qualified form. Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java'
PROOF = '/root/C08SerpuloRoomJoinLiquidProof'
OWNER = 'SourcePlanetGeneratorState.source_serpulo_room_join_liquid_state'
PREFIX = 'source_serpulo_room_join_liquid_state'
TESTS = ['test_c08_serpulo_room_join_liquid_registration', 'test_all_c08_serpulo_room_join_liquid_input_evidence_is_exact', 'test_serpulo_room_join_liquid_state', 'test_reference_graph_and_actual_c08_serpulo_room_join_liquid']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java']
EXACT_EXPRS = ['            void joinLiquid(int x1, int y1, int x2, int y2){', '                int rad = rand.random(7, 11);', '                int avoid = 2 + rad;', '                var path = pathfind(x1, y1, x2, y2, tile -> (tile.solid() || !tile.floor().isLiquid ? 70f : 0f) + noise(tile.x, tile.y, 2, 0.4f, 1f / nscl) * 500, Astar.manhattan);', '                    if(Mathf.dst2(t.x, t.y, x2, y2) <= avoid * avoid){', '                            if(Structs.inBounds(wx, wy, width, height) && Mathf.within(x, y, rad)){', '                                other.setBlock(Blocks.air);', '                                if(Mathf.within(x, y, rad - 1) && !other.floor().isLiquid){', '                                    other.setFloor((Floor)(floor == Blocks.sand || floor == Blocks.salt ? Blocks.sandWater : Blocks.darksandTaintedWater));']
JAVA_METHOD = 'SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int)'
JAVA_CLASS = 'mindustry.maps.planet.SerpuloPlanetGenerator'
DEFERRED = ['SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) Windows Godot proof -- debt in GOAL.md section 5: the N2833 proof runs headless on Linux here and waits for a Windows Godot run.', 'SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) FREE-check: FREE-check 6 steps at HEAD 744cf50f (2026-12-17): java_method full-form + prefix + bare shorthand (getEmissiveColor/join/connect/joinLiquid/connectLiquid/generate) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2833 free. No twin; SerpuloPlanetGenerator.getColor(Vec3, Color) twin via N2787 is a different method and is NOT slotted here.', 'Frame (research C8-40 SLOT-B15): noise/chance-value descriptor confirmed by main thread at numbering N2833; noise/Rand values precomputed, no noise/Rand bit-exact port; no F1-F6, no twin-register.', "Bundled-slice note: the six N2833 methods (SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color), SerpuloPlanetGenerator.Room.join(int, int, int, int), SerpuloPlanetGenerator.Room.connect(Room), SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int), SerpuloPlanetGenerator.Room.connectLiquid(Room), AsteroidGenerator.generate()) have their own register scripts merging into the SAME N2833 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD home per draft stem: SourcePlanetGeneratorState.gd (getEmissiveColor between getHeight and genTile, Room join/connect/joinLiquid/connectLiquid after Serpulo noise before Tantros block, AsteroidGenerator.generate after asteroid before getSectorSize). Room is a local class inside SerpuloPlanetGenerator.generate, java_method uses the Room qualified form. Canonical-only: no /type/ source, no mirror.', 'SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) live side effects are descriptor values only; no live entity/noise object is ported, callee results precomputed.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'x1': a('int', '            void joinLiquid(int x1, int y1, int x2, int y2){', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field x1.'),
        'y1': a('int', '            void joinLiquid(int x1, int y1, int x2, int y2){', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field y1.'),
        'x2': a('int', '            void joinLiquid(int x1, int y1, int x2, int y2){', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field x2.'),
        'y2': a('int', '            void joinLiquid(int x1, int y1, int x2, int y2){', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field y2.'),
        'nscl_rand': a('float', '                float nscl = rand.random(100f, 140f) * 6f;', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field nscl_rand.'),
        'rad': a('int', '                int rad = rand.random(7, 11);', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field rad.'),
        'path': a('Array', '                var path = pathfind(x1, y1, x2, y2, tile -> (tile.solid() || !tile.floor().isLiquid ? 70f : 0f) + noise(tile.x, tile.y, 2, 0.4f, 1f / nscl) * 500, Astar.manhattan);', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field path.'),
        'width': a('int', '                            if(Structs.inBounds(wx, wy, width, height) && Mathf.within(x, y, rad)){', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field width.'),
        'height': a('int', '                            if(Structs.inBounds(wx, wy, width, height) && Mathf.within(x, y, rad)){', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field height.'),
        'cells': a('Dictionary', '                                if(Mathf.within(x, y, rad - 1) && !other.floor().isLiquid){', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field cells.'),
    }
    method_outputs = {
        'nscl': a('float', '                float nscl = rand.random(100f, 140f) * 6f;', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field nscl.'),
        'rad': a('int', '                int rad = rand.random(7, 11);', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field rad.'),
        'avoid': a('int', '                int avoid = 2 + rad;', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field avoid.'),
        'heuristic': a('Dictionary', '                var path = pathfind(x1, y1, x2, y2, tile -> (tile.solid() || !tile.floor().isLiquid ? 70f : 0f) + noise(tile.x, tile.y, 2, 0.4f, 1f / nscl) * 500, Astar.manhattan);', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field heuristic.'),
        'ops': a('Array', '                                other.setBlock(Blocks.air);', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field ops.'),
        'skipped': a('int', '                    if(Mathf.dst2(t.x, t.y, x2, y2) <= avoid * avoid){', 'Source-backed SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int) field skipped.'),
    }
    return method_inputs, method_outputs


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
    entries = [('N2833', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2833', {})
    source_symbols.upsert_source_slice(GODOT, 'N2833', dict(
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

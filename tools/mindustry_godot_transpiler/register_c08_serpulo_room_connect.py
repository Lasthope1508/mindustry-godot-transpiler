"""SerpuloPlanetGenerator.Room.connect(Room) (N2833, bundled).

SerpuloPlanetGenerator.Room.connect(Room) is one of the six methods of N2833 (research C8-40 SLOT-B15, Tier B, canonical-only -- no /type/ source in this bundle, nothing mirrors into the type JSONs).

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
PROOF = '/root/C08SerpuloRoomConnectProof'
OWNER = 'SourcePlanetGeneratorState.source_serpulo_room_connect_state'
PREFIX = 'source_serpulo_room_connect_state'
TESTS = ['test_c08_serpulo_room_connect_registration', 'test_all_c08_serpulo_room_connect_input_evidence_is_exact', 'test_serpulo_room_connect_state', 'test_reference_graph_and_actual_c08_serpulo_room_connect']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java']
EXACT_EXPRS = ['            void connect(Room to){', '                if(!connected.add(to) || to == this) return;', '                Vec2 midpoint = Tmp.v1.set(to.x, to.y).add(x, y).scl(0.5f);', '                rand.nextFloat();', '                if(indirectPaths){', '                    midpoint.add(Tmp.v2.set(1, 0f).setAngle(Angles.angle(to.x, to.y, x, y) + 90f * (rand.chance(0.5) ? 1f : -1f)).scl(Tmp.v1.dst(x, y) * 2f));', '                    midpoint.add(Tmp.v2.setToRandomDirection(rand).scl(Tmp.v1.dst(x, y)));', '                midpoint.sub(width/2f, height/2f).limit(width / 2f / Mathf.sqrt3).add(width/2f, height/2f);', '                int mx = (int)midpoint.x, my = (int)midpoint.y;', '                join(x, y, mx, my);', '                join(mx, my, to.x, to.y);']
JAVA_METHOD = 'SerpuloPlanetGenerator.Room.connect(Room)'
JAVA_CLASS = 'mindustry.maps.planet.SerpuloPlanetGenerator'
DEFERRED = ['SerpuloPlanetGenerator.Room.connect(Room) Windows Godot proof -- debt in GOAL.md section 5: the N2833 proof runs headless on Linux here and waits for a Windows Godot run.', 'SerpuloPlanetGenerator.Room.connect(Room) FREE-check: FREE-check 6 steps at HEAD 744cf50f (2026-12-17): java_method full-form + prefix + bare shorthand (getEmissiveColor/join/connect/joinLiquid/connectLiquid/generate) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2833 free. No twin; SerpuloPlanetGenerator.getColor(Vec3, Color) twin via N2787 is a different method and is NOT slotted here.', 'Frame (research C8-40 SLOT-B15): noise/chance-value descriptor confirmed by main thread at numbering N2833; noise/Rand values precomputed, no noise/Rand bit-exact port; no F1-F6, no twin-register.', "Bundled-slice note: the six N2833 methods (SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color), SerpuloPlanetGenerator.Room.join(int, int, int, int), SerpuloPlanetGenerator.Room.connect(Room), SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int), SerpuloPlanetGenerator.Room.connectLiquid(Room), AsteroidGenerator.generate()) have their own register scripts merging into the SAME N2833 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD home per draft stem: SourcePlanetGeneratorState.gd (getEmissiveColor between getHeight and genTile, Room join/connect/joinLiquid/connectLiquid after Serpulo noise before Tantros block, AsteroidGenerator.generate after asteroid before getSectorSize). Room is a local class inside SerpuloPlanetGenerator.generate, java_method uses the Room qualified form. Canonical-only: no /type/ source, no mirror.', 'SerpuloPlanetGenerator.Room.connect(Room) live side effects are descriptor values only; no live entity/noise object is ported, callee results precomputed.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'room': a('Dictionary', '            void connect(Room to){', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field room.'),
        'to': a('Dictionary', '            void connect(Room to){', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field to.'),
        'connected_ids': a('Array', '                if(!connected.add(to) || to == this) return;', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field connected_ids.'),
        'indirect_paths': a('bool', '                if(indirectPaths){', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field indirect_paths.'),
        'width': a('int', '                midpoint.sub(width/2f, height/2f).limit(width / 2f / Mathf.sqrt3).add(width/2f, height/2f);', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field width.'),
        'height': a('int', '                midpoint.sub(width/2f, height/2f).limit(width / 2f / Mathf.sqrt3).add(width/2f, height/2f);', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field height.'),
        'chance_result': a('bool', '                    midpoint.add(Tmp.v2.set(1, 0f).setAngle(Angles.angle(to.x, to.y, x, y) + 90f * (rand.chance(0.5) ? 1f : -1f)).scl(Tmp.v1.dst(x, y) * 2f));', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field chance_result.'),
        'random_direction': a('Vector2', '                    midpoint.add(Tmp.v2.setToRandomDirection(rand).scl(Tmp.v1.dst(x, y)));', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field random_direction.'),
    }
    method_outputs = {
        'connected_ids': a('Array', '                if(!connected.add(to) || to == this) return;', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field connected_ids.'),
        'midpoint': a('Vector2', '                Vec2 midpoint = Tmp.v1.set(to.x, to.y).add(x, y).scl(0.5f);', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field midpoint.'),
        'mx': a('int', '                int mx = (int)midpoint.x, my = (int)midpoint.y;', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field mx.'),
        'my': a('int', '                int mx = (int)midpoint.x, my = (int)midpoint.y;', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field my.'),
        'ops': a('Array', '                join(x, y, mx, my);', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field ops.'),
        'returned_early': a('bool', '                if(!connected.add(to) || to == this) return;', 'Source-backed SerpuloPlanetGenerator.Room.connect(Room) field returned_early.'),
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

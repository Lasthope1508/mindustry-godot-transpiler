"""SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) (N2833, bundled).

SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) is one of the six methods of N2833 (research C8-40 SLOT-B15, Tier B, canonical-only -- no /type/ source in this bundle, nothing mirrors into the type JSONs).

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
PROOF = '/root/C08SerpuloGetEmissiveColorProof'
OWNER = 'SourcePlanetGeneratorState.source_serpulo_get_emissive_color_state'
PREFIX = 'source_serpulo_get_emissive_color_state'
TESTS = ['test_c08_serpulo_get_emissive_color_registration', 'test_all_c08_serpulo_get_emissive_color_input_evidence_is_exact', 'test_serpulo_get_emissive_color_state', 'test_reference_graph_and_actual_c08_serpulo_get_emissive_color']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java']
EXACT_EXPRS = ['    public void getEmissiveColor(Vec3 position, Color out){', '        float dst = 999f, captureDst = 999f, lightScl = 0f;', '            if(sector.hasEnemyBase() && !sector.isCaptured()){', '                dst = Math.min(dst, position.dst(sector.tile.v) - (sector.preset != null ? sector.preset.difficulty/10f * 0.03f - 0.03f : 0f));', '            }else if(sector.hasBase()){', '        lightScl = Math.min(lightScl / 50000f, 1.3f);', '        if(lightScl < 1f) lightScl = Interp.pow5Out.apply(lightScl);', '        }else if(captureDst*metalDstScl + Simplex.noise3d(seed, 3, 0.4, 9f, position.x, position.y + 600f, position.z)*0.07f < 0.05 * lightScl){']
JAVA_METHOD = 'SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color)'
JAVA_CLASS = 'mindustry.maps.planet.SerpuloPlanetGenerator'
DEFERRED = ['SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) Windows Godot proof -- debt in GOAL.md section 5: the N2833 proof runs headless on Linux here and waits for a Windows Godot run.', 'SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) FREE-check: FREE-check 6 steps at HEAD 744cf50f (2026-12-17): java_method full-form + prefix + bare shorthand (getEmissiveColor/join/connect/joinLiquid/connectLiquid/generate) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2833 free. No twin; SerpuloPlanetGenerator.getColor(Vec3, Color) twin via N2787 is a different method and is NOT slotted here.', 'Frame (research C8-40 SLOT-B15): noise/chance-value descriptor confirmed by main thread at numbering N2833; noise/Rand values precomputed, no noise/Rand bit-exact port; no F1-F6, no twin-register.', "Bundled-slice note: the six N2833 methods (SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color), SerpuloPlanetGenerator.Room.join(int, int, int, int), SerpuloPlanetGenerator.Room.connect(Room), SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int), SerpuloPlanetGenerator.Room.connectLiquid(Room), AsteroidGenerator.generate()) have their own register scripts merging into the SAME N2833 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD home per draft stem: SourcePlanetGeneratorState.gd (getEmissiveColor between getHeight and genTile, Room join/connect/joinLiquid/connectLiquid after Serpulo noise before Tantros block, AsteroidGenerator.generate after asteroid before getSectorSize). Room is a local class inside SerpuloPlanetGenerator.generate, java_method uses the Room qualified form. Canonical-only: no /type/ source, no mirror.', 'SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) live side effects are descriptor values only; no live entity/noise object is ported, callee results precomputed.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'position': a('Vector3', '    public void getEmissiveColor(Vec3 position, Color out){', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field position.'),
        'seed': a('int', '            dst*metalDstScl + Simplex.noise3d(seed + 1, 3, 0.4, 5.5f, position.x, position.y + 200f, position.z)*0.08f + ((basePos.dst(position) + 0.00f) % freq < freq/2f ? 1f : 0f) * 0.07f < 0.08f/* || dst <= 0.0001f*/ :', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field seed.'),
        'sectors': a('Array', '        Object[] sectors = Planets.serpulo.sectors.items;', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field sectors.'),
        'crux_color': a('Color', '            out.set(Team.crux.color)', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field crux_color.'),
        'sharded_color': a('Color', '            out.set(Team.sharded.color).mul(0.7f + Simplex.noise3d(seed, 1, 1, 9f, position.x, position.y + 99f, position.z) * 0.4f)', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field sharded_color.'),
        'out_color': a('Color', '    public void getEmissiveColor(Vec3 position, Color out){', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field out_color.'),
        'near_noise': a('float', '            dst*metalDstScl + Simplex.noise3d(seed + 1, 3, 0.4, 5.5f, position.x, position.y + 200f, position.z)*0.08f + ((basePos.dst(position) + 0.00f) % freq < freq/2f ? 1f : 0f) * 0.07f < 0.08f/* || dst <= 0.0001f*/ :', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field near_noise.'),
        'far_noise': a('float', '            dst*metalDstScl + Simplex.noise3d(seed, 3, 0.4, 9f, position.x, position.y + 370f, position.z)*0.06f < 0.045){', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field far_noise.'),
        'capture_noise': a('float', '        }else if(captureDst*metalDstScl + Simplex.noise3d(seed, 3, 0.4, 9f, position.x, position.y + 600f, position.z)*0.07f < 0.05 * lightScl){', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field capture_noise.'),
        'mul_noise': a('float', '                .mul(0.8f + Simplex.noise3d(seed, 1, 1, 9f, position.x, position.y + 99f, position.z) * 0.4f)', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field mul_noise.'),
        'lerp_noise': a('float', '                .lerp(Team.sharded.color, 0.2f*Simplex.noise3d(seed, 1, 1, 9f, position.x, position.y + 999f, position.z)).toFloatBits();', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field lerp_noise.'),
    }
    method_outputs = {
        'out_color': a('Color', '            out.set(Team.crux.color)', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field out_color.'),
        'branch': a('String', '            out.set(Team.crux.color)', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field branch.'),
        'dst': a('float', '        float dst = 999f, captureDst = 999f, lightScl = 0f;', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field dst.'),
        'capture_dst': a('float', '        float dst = 999f, captureDst = 999f, lightScl = 0f;', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field capture_dst.'),
        'light_scl': a('float', '        lightScl = Math.min(lightScl / 50000f, 1.3f);', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field light_scl.'),
        'near_base': a('bool', '        if(position.dst(basePos) < 0.3f ?', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field near_base.'),
        'capture_checked': a('bool', '        }else if(captureDst*metalDstScl + Simplex.noise3d(seed, 3, 0.4, 9f, position.x, position.y + 600f, position.z)*0.07f < 0.05 * lightScl){', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field capture_checked.'),
        'ops': a('Array', '            out.set(Team.crux.color)', 'Source-backed SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color) field ops.'),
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

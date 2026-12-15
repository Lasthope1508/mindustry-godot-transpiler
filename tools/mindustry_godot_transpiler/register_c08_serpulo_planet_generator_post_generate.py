"""SerpuloPlanetGenerator.postGenerate(Tiles) register (N2787, bundled).

SerpuloPlanetGenerator.postGenerate(Tiles) is one of the six bundled planet-generator methods of N2787 (batch C8-62, C8-38 SLOT-B10, Tier B, canonical-only).
Main thread CONFIRMED the noise-value precomputed frame at N2787 numbering (2026-12-15, precedent B8 N2785 / B9 N2786): noise results arrive precomputed, the bit-exact Simplex/Rand callee bodies are NOT ported or quoted, and GD computes every arithmetic/branch in exact Java order. postGenerate delegates to the already-ported BaseGenerator sibling by descriptor, its body is not re-quoted.
postGenerate delegate: enemy-base gate, basegen op first, Waves.generate descriptor only when ground spawns are exactly zero, with literal true/false tail args.

NOT a twin-register: java_method `SerpuloPlanetGenerator.postGenerate(Tiles)` is 0-hit in the ledger (exact and shorthand forms) and the decl+body pair is 0-hit in ledger exact_exprs (FREE-check at HEAD 817b92b6). One slice source for the method itself: core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java.

Bundled-slice note: this script registers ONLY SerpuloPlanetGenerator.postGenerate(Tiles). The other five methods of N2787 (ErekirPlanetGenerator.getHeight(Vec3); ErekirPlanetGenerator.getColor(Vec3, Color); ErekirPlanetGenerator.rawHeight(Vec3); ErekirPlanetGenerator.rawTemp(Vec3); SerpuloPlanetGenerator.onSectorLost(Sector); SerpuloPlanetGenerator.postGenerate(Tiles)) have their own register scripts and merge into the SAME N2787 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2786 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: bundle java_source contains no /type/, no merged type contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java'
JAVA_CLASS = 'mindustry.maps.planet.SerpuloPlanetGenerator'
PROOF = '/root/C08SerpuloPlanetGeneratorPostGenerateProof'
OWNER = 'SourcePlanetGeneratorState.source_serpulo_planet_generator_post_generate_state'
PREFIX = 'source_serpulo_planet_generator_post_generate'
TESTS = ['test_c08_serpulo_planet_generator_post_generate_registration', 'test_all_c08_serpulo_planet_generator_post_generate_input_evidence_is_exact', 'test_serpulo_planet_generator_post_generate_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_post_generate']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java']
EXACT_EXPRS = ['    public void postGenerate(Tiles tiles){', '            basegen.postGenerate();', '            if(spawner.countGroundSpawns() == 0){', '                state.rules.spawns = Waves.generate(sector.threat, new Rand(sector.id), state.rules.attackMode, true, false);']
JAVA_METHOD = 'SerpuloPlanetGenerator.postGenerate(Tiles)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SerpuloPlanetGenerator.postGenerate(Tiles) Windows Godot proof -- debt in GOAL.md section 5: the N2787 proof runs headless on Linux here and waits for a Windows Godot run.', 'SerpuloPlanetGenerator.postGenerate(Tiles) is CLEAN, verified at HEAD 817b92b6: java_method `SerpuloPlanetGenerator.postGenerate(Tiles)` is 0-hit in the ledger (exact and shorthand forms; shorthand hits belong to other classes/overloads), the decl+body pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_serpulo_planet_generator_post_generate` symbols before this slice. No twin-register needed.', 'Main thread CONFIRMED the noise-value precomputed frame at N2787 numbering (2026-12-15, precedent B8 N2785 / B9 N2786): noise results arrive precomputed, the bit-exact Simplex/Rand callee bodies are NOT ported or quoted, and GD computes every arithmetic/branch in exact Java order. postGenerate delegates to the already-ported BaseGenerator sibling by descriptor, its body is not re-quoted.', 'postGenerate delegate: enemy-base gate, basegen op first, Waves.generate descriptor only when ground spawns are exactly zero, with literal true/false tail args.', 'The other five methods of the N2787 bundle (ErekirPlanetGenerator.getHeight(Vec3); ErekirPlanetGenerator.getColor(Vec3, Color); ErekirPlanetGenerator.rawHeight(Vec3); ErekirPlanetGenerator.rawTemp(Vec3); SerpuloPlanetGenerator.onSectorLost(Sector); SerpuloPlanetGenerator.postGenerate(Tiles)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY SerpuloPlanetGenerator.postGenerate(Tiles).', 'Canonical-only: bundle java_source (maps/planet) contains no /type/, so no merged contract is hand-added to the type JSONs.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'tiles': a('Variant', '    public void postGenerate(Tiles tiles){', 'Tiles identity passthrough; the Java body never reads the parameter.'),
        'has_enemy_base': a('bool', '        if(sector.hasEnemyBase()){', 'sector.hasEnemyBase() precomputed; gate line already owned by N2704, not re-extracted.'),
        'ground_spawns': a('int', '            if(spawner.countGroundSpawns() == 0){', 'spawner.countGroundSpawns() precomputed, read only inside the enemy-base branch.'),
        'threat': a('float', '                state.rules.spawns = Waves.generate(sector.threat, new Rand(sector.id), state.rules.attackMode, true, false);', 'sector.threat for Waves.generate.'),
        'sector_id': a('int', '                state.rules.spawns = Waves.generate(sector.threat, new Rand(sector.id), state.rules.attackMode, true, false);', 'sector.id, the Rand seed.'),
        'attack_mode': a('bool', '                state.rules.spawns = Waves.generate(sector.threat, new Rand(sector.id), state.rules.attackMode, true, false);', 'state.rules.attackMode precomputed.'),
    }
    method_outputs = {
        'tiles': a('Variant', '    public void postGenerate(Tiles tiles){', 'Tiles identity returned unchanged.'),
        'ops': a('Array', '            basegen.postGenerate();', 'Ordered descriptor ops: basegen_post_generate, then waves_generate when ground spawns are zero.'),
        'spawns_set': a('bool', '                state.rules.spawns = Waves.generate(sector.threat, new Rand(sector.id), state.rules.attackMode, true, false);', 'True only when enemy base present and ground spawns zero.'),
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

    entries = [
        ('N2787', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2787', {})
    source_symbols.upsert_source_slice(GODOT, 'N2787', dict(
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

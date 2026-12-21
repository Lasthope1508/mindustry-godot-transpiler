"""Waves.generate(float,Rand,boolean,boolean) register (N2866, bundled).

Waves.generate(float,Rand,boolean,boolean) is one of the thirteen methods of N2866 (research C8-42 SLOT-A6, Tier A, canonical-only): ContentLoader.item(int); World.tile(int,int); World.tileWorld(float,float); MapObjectives.clear(); Maps.readWaves(String); Waves.generate(float); Waves.generate(float,Rand,boolean); Waves.generate(float,Rand,boolean,boolean); MappableContent.toString(); UnlockableContent.researchRequirements(); UnlockableContent.getDependencies(Cons<UnlockableContent>); UnlockableContent.unlockedNowHost(); UnlockableContent.locked().
Frame F5 approved by Lasthope 2026-12-21: delegate only; full 5-arg generate body is C7 later, callee result precomputed.
FREE-check at HEAD bf08796d: java_method exact/prefix/shorthand/bare 0-hit for all thirteen A6 methods (ContentLoader.item( hit is item(String) N2564, World.tile( hit is tile(int) N2690), body literals twin-owned as noted, registry stems and GD symbols 0-hit, planned files absent, N2866 free, ledger 2329 / registry 22845 before slice.
Bundled-slice note: thirteen register scripts merge into the SAME N2866 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. Canonical-only bundle (no /type/ java_source), no mirror contract.
GD home SourceWavesState, Java order within the home file.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Waves.java'
PROOF = '/root/C08WavesGenerateRandAttackAirProof'
OWNER = 'SourceWavesState.source_waves_generate_rand_attack_air_state'
PREFIX = 'source_waves_generate_rand_attack_air_state'
TESTS = ['test_c08_waves_generate_rand_attack_air_registration', 'test_all_c08_waves_generate_rand_attack_air_input_evidence_is_exact', 'test_waves_generate_rand_attack_air_state', 'test_reference_graph_and_actual_c08_waves_generate_rand_attack_air']
SLICE_SOURCES = ['core/src/mindustry/game/Waves.java']
EXACT_EXPRS = ['    public static Seq<SpawnGroup> generate(float difficulty, Rand rand, boolean attack, boolean airOnly){', '        return generate(difficulty, rand, attack, airOnly, false);']
JAVA_METHOD = 'Waves.generate(float,Rand,boolean,boolean)'
JAVA_CLASS = 'mindustry.game.Waves'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Waves.generate(float,Rand,boolean,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2866 proof runs headless on Linux here and waits for a Windows Godot run.', 'Frame F5 approved by Lasthope 2026-12-21: delegate only; full 5-arg generate body is C7 later, callee result precomputed.', 'Twin/frame approved by Lasthope 2026-12-21 (research C8-42 SLOT-A6, Tier A, canonical-only bundle).', 'Bundled-slice note: the thirteen N2866 methods (ContentLoader.item(int); World.tile(int,int); World.tileWorld(float,float); MapObjectives.clear(); Maps.readWaves(String); Waves.generate(float); Waves.generate(float,Rand,boolean); Waves.generate(float,Rand,boolean,boolean); MappableContent.toString(); UnlockableContent.researchRequirements(); UnlockableContent.getDependencies(Cons<UnlockableContent>); UnlockableContent.unlockedNowHost(); UnlockableContent.locked()) have their own register scripts merging into the SAME N2866 ledger entry; merge idempotent and order preserving.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'difficulty': a('float', '    public static Seq<SpawnGroup> generate(float difficulty, Rand rand, boolean attack, boolean airOnly){', 'Difficulty.'),
        'rand': a('Variant', '    public static Seq<SpawnGroup> generate(float difficulty, Rand rand, boolean attack, boolean airOnly){', 'Rand token.'),
        'attack': a('bool', '    public static Seq<SpawnGroup> generate(float difficulty, Rand rand, boolean attack, boolean airOnly){', 'Attack flag.'),
        'air_only': a('bool', '    public static Seq<SpawnGroup> generate(float difficulty, Rand rand, boolean attack, boolean airOnly){', 'Air-only flag.'),
        'callee_result': a('Variant', '        return generate(difficulty, rand, attack, airOnly, false);', 'Delegate callee result.')
    }
    method_outputs = {
        'spawns': a('Variant', '        return generate(difficulty, rand, attack, airOnly, false);', 'Callee result verbatim.'),
        'naval': a('bool', '        return generate(difficulty, rand, attack, airOnly, false);', 'Naval false.')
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
        ('N2866', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2866', {})
    source_symbols.upsert_source_slice(GODOT, 'N2866', dict(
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

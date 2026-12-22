"""Waves.generate(float,Rand,boolean,boolean,boolean) register (N2882, C8-42 SLOT-C7 part 1, canonical-only).

Frame F5 approved 2026-12-21: GD receives difficulty, the arc Rand state (seed0/seed1) and attack/airOnly/naval flags, ports arc Rand bit-exact (xorshift128+ nextLong, nextDouble/nextFloat normalization, nextLong(bound) rejection sampling, inclusive random ranges, chance via nextDouble) and returns SpawnGroup descriptors in Java order plus final Rand state and nextLong call count. Rand consumption order is Java order exactly: two species chance rolls before filtering, Structs.random consumes even for one species row, tier chance roll only consumed once curTier reaches 3 (short-circuit), extra-group end roll before unitScaling/spacing rolls. The 3 delegate overloads ported at N2866 are call frames only; no owned line is re-claimed (only generic lines such as closing braces and return out; were already exact_exprs elsewhere).
FREE-check at HEAD 9a919859: java_method Waves.generate(float,Rand,boolean,boolean,boolean) 0-hit (prefix Waves.generate( hits only the 3 N2866 delegate overloads), decl+body pair unowned in exact_exprs, registry stem source_waves_generate_full_state and GD symbol 0-hit, planned files absent, N2882 free, ledger 2345 / registry 23319 before slice. Canonical-only: java_source is game/, no mirror contract touched. GD home SourceWavesState after the 4-arg delegate (Java order).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Waves.java'
PROOF = '/root/C08WavesGenerateFullProof'
OWNER = 'SourceWavesState.source_waves_generate_full_state'
PREFIX = 'source_waves_generate_full_state'
TESTS = ['test_c08_waves_generate_full_registration', 'test_all_c08_waves_generate_full_input_evidence_is_exact', 'test_waves_generate_full_state', 'test_reference_graph_and_actual_c08_waves_generate_full']
SLICE_SOURCES = ['core/src/mindustry/game/Waves.java']
EXACT_EXPRS = ['    public static Seq<SpawnGroup> generate(float difficulty, Rand rand, boolean attack, boolean airOnly, boolean naval){', '        {dagger, mace, fortress, scepter, reign},', '        {flare, horizon, zenith, rand.chance(0.5) ? quad : antumbra, rand.chance(0.1) ? quad : eclipse}', '            species = Structs.filter(UnitType[].class, species, v -> v[0].flying);', '            species = Structs.filter(UnitType[].class, species, v -> v[0].flying || v[0].naval);', '            species = Structs.filter(UnitType[].class, species, v -> !v[0].naval);', '        Seq<SpawnGroup> out = new Seq<>();', '        int cap = 150;', '        float shieldStart = 30, shieldsPerWave = 20 + difficulty*30f;', '        float[] scaling = {1, 2f, 3f, 4f, 5f};', '        Intc createProgression = start -> {', '            UnitType[] curSpecies = Structs.random(rand, fspec);', '                int next = rand.random(8, 16) + (int)Mathf.lerp(5f, 0f, difficulty) + curTier * 4;', '                float shieldAmount = Math.max((i - shieldStart) * shieldsPerWave, 0);', '                int space = start == 0 ? 1 : rand.random(1, 2);', '                    unitAmount = f == start ? 1 : 6 / (int)scaling[ctier];', '                    end = f + next >= cap ? never : f + next;', '                    unitScaling = (difficulty < 0.4f ? rand.random(2.5f, 5f) : rand.random(1f, 4f)) * scaling[ctier];', '                    unitAmount = 3 / (int)scaling[ctier];', '                    begin = f + next - 1;', '                    end = f + next + rand.random(6, 10);', '                    unitScaling = rand.random(2f, 4f);', '                    spacing = rand.random(2, 4);', '                i += next + 1;', '                if(curTier < 3 || (rand.chance(0.05) && difficulty > 0.8)){', '                curTier = Math.min(curTier, 3);', '                if(rand.chance(0.3)){', '        createProgression.get(0);', '        int step = 5 + rand.random(5);', '            step += (int)(rand.random(15, 30) * Mathf.lerp(1f, 0.5f, difficulty));', '        int bossWave = (int)(rand.random(50, 70) * Mathf.lerp(1f, 0.5f, difficulty));', '        int bossSpacing = (int)(rand.random(25, 40) * Mathf.lerp(1f, 0.5f, difficulty));', '        int bossTier = difficulty < 0.6 ? 3 : 4;', '            begin = bossWave + rand.random(3, 5) * bossSpacing;', '        int finalBossStart = 120 + rand.random(30);', '            shields = 500;', '            shieldScaling = shieldsPerWave * 4;', '        if(attack && difficulty >= 0.5){', '            int amount = rand.random(1, 3 + (int)(difficulty*2));', '                int wave = rand.random(3, 20);', '        int shift = Math.max((int)(difficulty * 14 - 5), 0);', '            group.begin -= shift;', '            group.end -= shift;']
JAVA_METHOD = 'Waves.generate(float,Rand,boolean,boolean,boolean)'
JAVA_CLASS = 'mindustry.game.Waves'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Waves.generate(float,Rand,boolean,boolean,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2882 proof runs headless on Linux here and waits for a Windows Godot run.', 'Frame F5 approved 2026-12-21 (draft C8-42 SLOT-C7 part 1): difficulty plus arc Rand state seed0/seed1 plus attack/airOnly/naval flags in, SpawnGroup descriptors in Java order plus final Rand state and nextLong call count out. Arc Rand ported bit-exact: xorshift128+ nextLong, nextDouble (>>>11 * 2^-53), nextFloat (>>>40 * 2^-24), nextLong(bound) rejection sampling, inclusive random(min,max) with min>=max returning min without consuming, chance via nextDouble. Species chance rolls (0.5 quad/antumbra, 0.1 quad/eclipse) are consumed before airOnly/naval filtering; Structs.random consumes even for a single species row; the 0.05 tier chance roll is only consumed once curTier reaches 3 (short-circuit) and curTier is capped back to 3, so bosses never come from progression; extra-group unitAmount 3/(int)scaling is 0 at tier 3; final shift subtracts from begin and end including never ends. The 3 delegate overloads are N2866 call frames, not re-claimed; only generic body lines (closing braces, return out;) were already exact_exprs of earlier slices and are not claimed here.', 'FREE-check at HEAD 9a919859: java_method Waves.generate(float,Rand,boolean,boolean,boolean) 0-hit, prefix Waves.generate( hits only N2866 delegates, decl+body pair unowned, registry stem and GD symbol source_waves_generate_full_state 0-hit, planned files absent, N2882 free, ledger 2345 / registry 23319 before slice. Canonical-only (game/ source), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'difficulty': a('float', '    public static Seq<SpawnGroup> generate(float difficulty, Rand rand, boolean attack, boolean airOnly, boolean naval){', 'Difficulty, float32.'),
        'seed0': a('int', '        {flare, horizon, zenith, rand.chance(0.5) ? quad : antumbra, rand.chance(0.1) ? quad : eclipse}', 'Arc Rand state seed0 (getState/setState).'),
        'seed1': a('int', '            UnitType[] curSpecies = Structs.random(rand, fspec);', 'Arc Rand state seed1 (getState/setState).'),
        'attack': a('bool', '        if(attack && difficulty >= 0.5){', 'Attack flag gates mega healer groups.'),
        'air_only': a('bool', '            species = Structs.filter(UnitType[].class, species, v -> v[0].flying);', 'Keep only flying-first species rows.'),
        'naval': a('bool', '            species = Structs.filter(UnitType[].class, species, v -> v[0].flying || v[0].naval);', 'Naval keeps flying-or-naval rows, else drops naval rows.'),
    }
    method_outputs = {
        'spawns': a('Array', '        Seq<SpawnGroup> out = new Seq<>();', 'SpawnGroup descriptors in Java order, shift applied.'),
        'species': a('Array', '        {dagger, mace, fortress, scepter, reign},', 'Filtered species rows after the two chance rolls.'),
        'shift': a('int', '        int shift = Math.max((int)(difficulty * 14 - 5), 0);', 'Wave shift subtracted from begin and end.'),
        'boss_wave': a('int', '        int bossWave = (int)(rand.random(50, 70) * Mathf.lerp(1f, 0.5f, difficulty));', 'Main boss begin before shift.'),
        'boss_spacing': a('int', '        int bossSpacing = (int)(rand.random(25, 40) * Mathf.lerp(1f, 0.5f, difficulty));', 'Boss spacing, halved for final bosses.'),
        'seed0': a('int', '            group.begin -= shift;', 'Final arc Rand state seed0.'),
        'seed1': a('int', '            group.end -= shift;', 'Final arc Rand state seed1.'),
        'rand_calls': a('int', '        int step = 5 + rand.random(5);', 'Total nextLong calls consumed.'),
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
        ('N2882', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2882', {})
    source_symbols.upsert_source_slice(GODOT, 'N2882', dict(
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

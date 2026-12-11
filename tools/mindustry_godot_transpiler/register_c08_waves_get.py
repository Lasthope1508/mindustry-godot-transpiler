"""Register Waves.get() (N2683).

Waves.get() (Waves.java:17-256) is the single method of N2683
(batch C8-41, C8-32 SLOT-C1, Tier C, CANONICAL-ONLY):
public Seq<SpawnGroup> get(){
        if(spawns == null && dagger != null){
            spawns = Seq.with( ... 28 SpawnGroups ... );
        }
        return spawns == null ? new Seq<>() : spawns;
on `public class Waves{` (Waves.java). Frame (draft C8-32
SLOT-C1): the default spawn table as data -- 28 groups (the
draft said 27; the pinned body builds 28, verified by count),
unit types and begin/end/spacing/max/unitScaling/shields/
shieldScaling/unitAmount/effect/items constants transcribed
exactly, SpawnGroup field defaults (SpawnGroup.java:23-48)
applied to unset fields. cached_spawns is the spawns field
(null until built), dagger_present is the precomputed
UnitTypes.dagger != null guard. Java caches the built table
and returns it as-is on later calls, and returns a fresh
empty Seq while dagger is null; GD preserves that aliasing
exactly (same Array for spawns/cached_spawns, fresh empty
Array per no-dagger call). This slice CREATES the new GD home
SourceWavesState.gd with pure data only. Waves.generate x4
stays F5-blocked (arc Rand bit-exact undecided) -- NOT ported.

NOT a twin-register: java_method `Waves.get()` is 0-hit in the
ledger and the distinctive body lines (decl, dagger guard,
Seq.with assignment, ternary return) are all 0-hit in ledger
exact_exprs, so the decl+body pair is clean. The registry has
0 `source_waves_get` symbols before this slice. No
twin-register needed.
One slice source for the method itself: core/src/mindustry/game/Waves.java.

CANONICAL-ONLY: java_source is game/Waves.java (no /type/),
so NO mirror contract is created in the type JSONs.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Waves.java'
PROOF = '/root/C08WavesGetProof'
OWNER = 'SourceWavesState.source_waves_get_state'
TESTS = ['test_c08_waves_get_registration', 'test_all_c08_waves_get_input_evidence_is_exact', 'test_waves_get_state', 'test_reference_graph_and_actual_c08_waves_get']
SLICE_SOURCES = ['core/src/mindustry/game/Waves.java', 'core/src/mindustry/game/SpawnGroup.java']
EXACT_EXPRS = ['    public Seq<SpawnGroup> get(){', '        if(spawns == null && dagger != null){', '            spawns = Seq.with(', '        return spawns == null ? new Seq<>() : spawns;', 'public class Waves{']
JAVA_METHOD = 'Waves.get()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Waves.get() Windows Godot proof -- debt in GOAL.md section 5: the N2683 proof runs headless on Linux here and waits for a Windows Godot run.', 'Waves.get() is CLEAN, verified at HEAD 173a53c1: java_method `Waves.get()` is 0-hit in the ledger and the distinctive body lines (decl, dagger guard, Seq.with assignment, ternary return) are all 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_waves_get` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-C1): cached_spawns is the spawns field (null until built), dagger_present is the precomputed UnitTypes.dagger != null guard. The 28-group default table is static data transcribed exactly from Waves.java:20-252 with SpawnGroup defaults (SpawnGroup.java:23-48) applied to unset fields; unitScaling default never is the float32 conversion 2147483648.0. Java aliasing preserved: cached table returned as-is, built table cached as the same Array, fresh empty Array per no-dagger call with cache staying null.', 'Draft correction: the C8-32 SLOT-C1 draft said 27 groups; the pinned get() body builds 28 SpawnGroups (counted in the test). Waves.generate x4 stays F5-blocked (arc Rand bit-exact undecided) and is NOT ported; this slice creates SourceWavesState.gd with pure data only.', 'CANONICAL-ONLY slice (java_source game/Waves.java, no /type/): no mirror contract is created in the type JSONs for N2683.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'cached_spawns': a('Variant', '    private Seq<SpawnGroup> spawns;', 'The spawns cache field before the call (Waves.java:15): null until the table is built, then the cached 28-group Array.'),
        'dagger_present': a('bool', '        if(spawns == null && dagger != null){', 'The precomputed UnitTypes.dagger != null guard (Waves.java:18): the table only builds once unit types are loaded.'),
    }
    method_outputs = {
        'spawns': a('Array', '        return spawns == null ? new Seq<>() : spawns;', 'The returned spawn table (Waves.java:255): the cached/built 28-group Array as-is, or a fresh empty Array while dagger is null.'),
        'cached_spawns': a('Variant', '            spawns = Seq.with(', 'The spawns cache field after the call (Waves.java:19): the built table once dagger is present, unchanged otherwise.'),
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
        ('N2683', OWNER, 'source_waves_get', JAVA_FILE, 'mindustry.game.Waves', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Waves.get() state from Waves.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Waves.get() state from Waves.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2683', {})
    source_symbols.upsert_source_slice(GODOT, 'N2683', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Waves'),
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

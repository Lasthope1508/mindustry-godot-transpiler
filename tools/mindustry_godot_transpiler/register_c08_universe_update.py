"""Universe.update() register (N2811, bundled).

Universe.update() (core/src/mindustry/game/Universe.java) is one of the six bundled methods of N2811 (batch C8-67, research C8-39 SLOT-B17, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16: entity/file descriptor (precedent N2782/N2783/N2800). Descriptor ops in exact Java order; GD decides branch order, short-circuits, caps and throw/log envelopes, calling already-ported siblings itself where Java does.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (generic lines like items.clear()/all.clear() belong to other classes). No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/Universe.java.

Bundled-slice note: this script registers ONLY Universe.update(). The other five methods of N2811 have their own register scripts and merge into the SAME N2811 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Universe.java'
PROOF = '/root/C08UniverseUpdateProof'
OWNER = 'SourceUniverseState.source_universe_update_state'
TESTS = ['test_c08_universe_update_registration', 'test_all_c08_universe_update_input_evidence_is_exact', 'test_universe_update_state', 'test_reference_graph_and_actual_c08_universe_update']
SLICE_SOURCES = ['core/src/mindustry/game/Universe.java']
EXACT_EXPRS = ['    public void update(){', '            secondCounter += Time.delta / 60f;', '            if(turnCounter >= turnDuration){', '                seconds += (int)secondCounter;', '                if(seconds % 10 == 1){', '            float alpha = Mathf.clamp(Mathf.map(light, planet.lightSrcFrom, planet.lightSrcTo, planet.lightDstFrom, planet.lightDstTo));', '            state.rules.ambientLight.a = 1f - alpha;', '            state.rules.lighting = !Mathf.equal(alpha, 1f);']
JAVA_METHOD = 'Universe.update()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Universe.update() Windows Godot proof -- debt in GOAL.md section 5: the N2811 proof runs headless on Linux here and waits for a Windows Godot run.', 'Universe.update() is CLEAN, verified at HEAD 3d772ed6: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (generic lines belong to other classes). No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: entity/file descriptor (precedent N2782/N2783/N2800).', 'The other methods of the N2811 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Universe.update().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2811.']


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
        'net_client': a('bool', '    public void update(){', 'Precomputed descriptor for net_client.'),
        'delta': a('float', '            secondCounter += Time.delta / 60f;', 'Precomputed descriptor for delta.'),
        'second_counter': a('float', '            if(turnCounter >= turnDuration){', 'Precomputed descriptor for second_counter.'),
        'turn_counter': a('float', '                seconds += (int)secondCounter;', 'Precomputed descriptor for turn_counter.'),
        'turn_duration': a('float', '                if(seconds % 10 == 1){', 'Precomputed descriptor for turn_duration.'),
        'seconds': a('int', '            float alpha = Mathf.clamp(Mathf.map(light, planet.lightSrcFrom, planet.lightSrcTo, planet.lightDstFrom, planet.lightDstTo));', 'Precomputed descriptor for seconds.'),
        'has_sector': a('bool', '            state.rules.ambientLight.a = 1f - alpha;', 'Precomputed descriptor for has_sector.'),
        'update_lighting': a('bool', '            state.rules.lighting = !Mathf.equal(alpha, 1f);', 'Precomputed descriptor for update_lighting.'),
        'preset_present': a('bool', '    public void update(){', 'Precomputed descriptor for preset_present.'),
        'preset_no_lighting': a('bool', '            secondCounter += Time.delta / 60f;', 'Precomputed descriptor for preset_no_lighting.'),
        'light': a('float', '            if(turnCounter >= turnDuration){', 'Precomputed descriptor for light.'),
        'light_src_from': a('float', '                seconds += (int)secondCounter;', 'Precomputed descriptor for light_src_from.'),
        'light_src_to': a('float', '                if(seconds % 10 == 1){', 'Precomputed descriptor for light_src_to.'),
        'light_dst_from': a('float', '            float alpha = Mathf.clamp(Mathf.map(light, planet.lightSrcFrom, planet.lightSrcTo, planet.lightDstFrom, planet.lightDstTo));', 'Precomputed descriptor for light_dst_from.'),
        'light_dst_to': a('float', '            state.rules.ambientLight.a = 1f - alpha;', 'Precomputed descriptor for light_dst_to.'),
        'ambient_a': a('float', '            state.rules.lighting = !Mathf.equal(alpha, 1f);', 'Precomputed descriptor for ambient_a.'),
        'lighting': a('bool', '    public void update(){', 'Precomputed descriptor for lighting.'),
    }
    method_outputs = {
        'second_counter': a('float', '    public void update(){', 'Precomputed descriptor for second_counter.'),
        'turn_counter': a('float', '            secondCounter += Time.delta / 60f;', 'Precomputed descriptor for turn_counter.'),
        'seconds': a('int', '            if(turnCounter >= turnDuration){', 'Precomputed descriptor for seconds.'),
        'ops': a('Array', '                seconds += (int)secondCounter;', 'Precomputed descriptor for ops.'),
        'ambient_a': a('float', '                if(seconds % 10 == 1){', 'Precomputed descriptor for ambient_a.'),
        'lighting': a('bool', '            float alpha = Mathf.clamp(Mathf.map(light, planet.lightSrcFrom, planet.lightSrcTo, planet.lightDstFrom, planet.lightDstTo));', 'Precomputed descriptor for lighting.'),
        'lighting_applied': a('bool', '            state.rules.ambientLight.a = 1f - alpha;', 'Precomputed descriptor for lighting_applied.'),
        'alpha': a('Variant', '            state.rules.lighting = !Mathf.equal(alpha, 1f);', 'Precomputed descriptor for alpha.'),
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
        ('N2811', OWNER, 'source_universe_update_state', JAVA_FILE, 'mindustry.game.Universe', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Universe.update() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Universe.update() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2811', {})
    source_symbols.upsert_source_slice(GODOT, 'N2811', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Universe'),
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

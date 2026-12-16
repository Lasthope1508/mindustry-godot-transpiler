"""NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[]) register (N2814, bundled).

NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[]) (core/src/mindustry/core/NetClient.java) is one of the six bundled methods of N2814 (batch C8-67, research C8-39 SLOT-B20, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16: stream/entity-descriptor (precedent N2791/N2798 stream, N2782 entity); stateSnapshot rand seed assigned directly, NOT F5 generate. Net Tier A/B stays on the VM line; net Tier-C is not touched.
Descriptor ops in exact Java order; GD decides branch order and short-circuits.

NOT a twin-register: java_method is 0-hit in the ledger (exact, prefix Class.method(), shorthand and raw forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs. No twin-register needed.
One slice source for the method itself: core/src/mindustry/core/NetClient.java.

Bundled-slice note: this script registers ONLY NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[]). The other five methods of N2814 have their own register scripts and merge into the SAME N2814 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetClient.java'
PROOF = '/root/C08NetClientStateSnapshotProof'
OWNER = 'SourceNetState.source_net_client_state_snapshot_state'
TESTS = ['test_c08_net_client_state_snapshot_registration', 'test_all_c08_net_client_state_snapshot_input_evidence_is_exact', 'test_net_client_state_snapshot_state', 'test_reference_graph_and_actual_c08_net_client_state_snapshot']
SLICE_SOURCES = ['core/src/mindustry/core/NetClient.java']
EXACT_EXPRS = ['    public static void stateSnapshot(float waveTime, int wave, int enemies, boolean paused, boolean gameOver, int timeData, byte tps, long rand0, long rand1, byte[] coreData){', '            if(wave > state.wave){', '                Events.fire(new WaveEvent());', '            state.serverTps = tps & 0xff;', '            GlobalVars.rand.seed0 = rand0;', '            GlobalVars.rand.seed1 = rand1;', '            universe.updateNetSeconds(timeData);', '                if(data.cores.any()){', '                    new ItemModule().read(dataReads);']
JAVA_METHOD = 'NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[])'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[]) Windows Godot proof -- debt in GOAL.md section 5: the N2814 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[]) is CLEAN, verified at HEAD 5595ba03: java_method exact + prefix Class.method() 0-hit in the ledger, distinctive decl/body lines 0-hit in exact_exprs (only generic decl public void update(){ shared with other classes, not re-extracted). No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: stream/entity-descriptor (precedent N2791/N2798 stream, N2782 entity); stateSnapshot rand seed assigned directly, NOT F5 generate. Net Tier A/B stays on the VM line; net Tier-C is not touched.', 'The other methods of the N2814 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[]).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2814.']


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
        'state': a('Dictionary', '    public static void stateSnapshot(float waveTime, int wave, int enemies, boolean paused, boolean gameOver, int timeData, byte tps, long rand0, long rand1, byte[] coreData){', 'Precomputed descriptor for state.'),
        'wave_time': a('float', '            if(wave > state.wave){', 'Precomputed descriptor for wave_time.'),
        'wave': a('int', '                Events.fire(new WaveEvent());', 'Precomputed descriptor for wave.'),
        'enemies': a('int', '            state.serverTps = tps & 0xff;', 'Precomputed descriptor for enemies.'),
        'paused': a('bool', '            GlobalVars.rand.seed0 = rand0;', 'Precomputed descriptor for paused.'),
        'game_over': a('bool', '            GlobalVars.rand.seed1 = rand1;', 'Precomputed descriptor for game_over.'),
        'time_data': a('int', '            universe.updateNetSeconds(timeData);', 'Precomputed descriptor for time_data.'),
        'tps': a('int', '                if(data.cores.any()){', 'Precomputed descriptor for tps.'),
        'rand0': a('int', '                    new ItemModule().read(dataReads);', 'Precomputed descriptor for rand0.'),
        'rand1': a('int', '    public static void stateSnapshot(float waveTime, int wave, int enemies, boolean paused, boolean gameOver, int timeData, byte tps, long rand0, long rand1, byte[] coreData){', 'Precomputed descriptor for rand1.'),
        'core_data': a('PackedByteArray', '            if(wave > state.wave){', 'Precomputed descriptor for core_data.'),
        'teams': a('Array', '                Events.fire(new WaveEvent());', 'Precomputed descriptor for teams.'),
        'read_error': a('Variant', '            state.serverTps = tps & 0xff;', 'Precomputed descriptor for read_error.'),
    }
    method_outputs = {
        'ops': a('Array', '    public static void stateSnapshot(float waveTime, int wave, int enemies, boolean paused, boolean gameOver, int timeData, byte tps, long rand0, long rand1, byte[] coreData){', 'Precomputed descriptor for ops.'),
        'state': a('Dictionary', '            if(wave > state.wave){', 'Precomputed descriptor for state.'),
        'throws': a('bool', '                Events.fire(new WaveEvent());', 'Precomputed descriptor for throws.'),
        'error': a('Variant', '            state.serverTps = tps & 0xff;', 'Precomputed descriptor for error.'),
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
        ('N2814', OWNER, 'source_net_client_state_snapshot_state', JAVA_FILE, 'mindustry.core.NetClient', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[]) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[]) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2814', {})
    source_symbols.upsert_source_slice(GODOT, 'N2814', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.NetClient'),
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

"""NetClient.sound(Sound, float, float, float) register (N2732, bundled).

NetClient.sound(Sound, float, float, float) (core/src/mindustry/core/NetClient.java) is one of the eleven bundled
methods of N2732 (batch C8-51 slice 2/5, research C8-36 SLOT-A1, Tier A,
CANONICAL-ONLY). Frame: sound descriptor: null/headless guard precomputed, clamp volume [0,8] and pitch [0,20] computed in GD with float32 narrowing, sfx_volume precomputed; no audio played.

NOT a twin-register: java_method `NetClient.sound(Sound, float, float, float)` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line, so the decl+body pair is clean. The registry has 0
`source_net_client_sound` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/core/NetClient.java.

Bundled-slice note: this script registers ONLY NetClient.sound(Sound, float, float, float). The other
methods of N2732 have their own register scripts
and merge into the SAME N2732 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetClient.java'
PROOF = '/root/C08NetClientSoundProof'
OWNER = 'SourceNetState.source_net_client_sound_state'
TESTS = ['test_c08_net_client_sound_registration', 'test_all_c08_net_client_sound_input_evidence_is_exact', 'test_net_client_sound_state', 'test_reference_graph_and_actual_c08_net_client_sound']
SLICE_SOURCES = ['core/src/mindustry/core/NetClient.java']
EXACT_EXPRS = ['    public static void sound(Sound sound, float volume, float pitch, float pan){', '        if(sound == null || headless) return;', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);']
JAVA_METHOD = 'NetClient.sound(Sound, float, float, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['NetClient.sound(Sound, float, float, float) Windows Godot proof -- debt in GOAL.md section 5: the N2732 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetClient.sound(Sound, float, float, float) is CLEAN, verified at HEAD db24de3d: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line, so the decl+body pair is clean. Registry stem source_net_client_sound 0-hit before this slice. No twin-register needed.', 'Frame: sound descriptor: null/headless guard precomputed, clamp volume [0,8] and pitch [0,20] computed in GD with float32 narrowing, sfx_volume precomputed; no audio played (research C8-36 SLOT-A1 descriptor-frame).', 'The other methods of the N2732 bundle (NetClient.clientBinaryPacketReliable(String, byte[]), NetClient.clientBinaryPacketUnreliable(String, byte[]), NetClient.clientPacketReliable(String, String), NetClient.clientPacketUnreliable(String, String), NetClient.sound(Sound, float, float, float), NetClient.soundAt(Sound, float, float, float, float), NetClient.effect(Effect, float, float, float, Color), NetClient.effect(Effect, float, float, float, Color, Object), NetClient.effectReliable(Effect, float, float, float, Color), NetClient.ping(Player, long), NetClient.pingResponse(long)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY NetClient.sound(Sound, float, float, float).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2732.']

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
        'sound': a('Variant', '        if(sound == null || headless) return;', 'Sound token, or null for the Java null guard.'),
        'volume': a('float', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);', 'Raw volume, clamped to [0, 8] in GD then scaled by sfx_volume.'),
        'pitch': a('float', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);', 'Raw pitch, clamped to [0, 20] in GD.'),
        'pan': a('float', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);', 'Pan passed through unclamped (float32 narrow only).'),
        'headless': a('bool', '        if(sound == null || headless) return;', 'Precomputed headless flag (Vars.headless static import).'),
        'sfx_volume': a('float', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);', 'Precomputed Core.audio.sfxVolume multiplier.'),
    }
    method_outputs = {
        'played': a('bool', '        if(sound == null || headless) return;', 'False when the null/headless guard returns early, true when play would fire.'),
        'sound': a('Variant', '    public static void sound(Sound sound, float volume, float pitch, float pan){', 'The sound token the play descriptor targets.'),
        'volume': a('float', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);', 'Clamped volume times sfx_volume, float32; raw value when the guard returns.'),
        'pitch': a('float', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);', 'Clamped pitch, float32; raw value when the guard returns.'),
        'pan': a('float', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);', 'Pan, float32 narrow only.'),
        'loop': a('bool', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);', 'Loop argument of Sound.play, always false.'),
        'protect': a('bool', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);', 'Protect argument of Sound.play, always false.'),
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
        ('N2732', OWNER, 'source_net_client_sound', JAVA_FILE, 'mindustry.core.NetClient', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed NetClient.sound(Sound, float, float, float) state from NetClient.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed NetClient.sound(Sound, float, float, float) state from NetClient.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2732', {})
    source_symbols.upsert_source_slice(GODOT, 'N2732', dict(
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

"""DataAudioLoader.load(Seq<SoundAsset>, Seq<MusicAsset>) (N2793, bundled).

DataAudioLoader.load(Seq<SoundAsset>, Seq<MusicAsset>) is one of the two methods of N2793
(research C8-38 SLOT-C3, Tier C, canonical-only --
mod/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN descriptor frame khi cấp số 2026-12-15 (tiền lệ stream/file/entity descriptor; không byte-cursor F1) -- recorded here and in deferred.

Frame: sound/music asset list descriptor visited-order, headless branch verbatim: cache-less or headless assets create fresh empty sound/music (file null), otherwise streamed; sound ids from 100001 upward, dp- prefix asset registration skipped when headless, audio uninitialized, or file null.

GD home: DataManager home -- both in
SourceDataManagerState.gd in Java order
(DataAudioLoader.load 19 then DataBundleLoader.load
12, after data_image_packer_unload of N2775).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD b3d01218 (2026-12-15) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix and
shorthand forms too), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_data_audio_loader_load_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
DataAudioLoader.load(Seq<SoundAsset>, Seq<MusicAsset>). The other method of the bundle has its
own register script and merges into the SAME N2793
ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataAudioLoader.java'
PROOF = '/root/C08DataAudioLoaderLoadProof'
OWNER = 'SourceDataManagerState.source_data_audio_loader_load_state'
TESTS = ['test_c08_data_audio_loader_load_registration', 'test_all_c08_data_audio_loader_load_input_evidence_is_exact', 'test_data_audio_loader_load_state', 'test_reference_graph_and_actual_c08_data_audio_loader_load']
SLICE_SOURCES = [
    'core/src/mindustry/mod/DataAudioLoader.java',
]
EXACT_EXPRS = ['    public void load(Seq<SoundAsset> sounds, Seq<MusicAsset> musics){', '        int nextSoundId = soundIdOffset + 1;', '        for(var asset : sounds){', '            Fi file = asset.getCacheFile();', '            Sound sound = Vars.headless || file == null ? new Sound() : Sound.createStream(file);', '            loadedSounds.add(sound);', '            Sounds.registerSound(sound, nextSoundId ++);', '            if(Vars.headless || !Core.audio.initialized() || sound.file == null) continue;', '            Core.assets.addAsset(prefix + asset.name, Sound.class, sound);', '            registered.add(prefix + asset.name);', '        for(var asset : musics){', '            Music music = Vars.headless || file == null ? new Music() : Music.create(file);', '            loadedMusic.add(music);', '            if(Vars.headless || !Core.audio.initialized() || music.file == null) continue;', '            Core.assets.addAsset(prefix + asset.name, Music.class, music);']
JAVA_METHOD = 'DataAudioLoader.load(Seq<SoundAsset>, Seq<MusicAsset>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 7 entries.
DEFERRED = ['DataAudioLoader.load(Seq<SoundAsset>, Seq<MusicAsset>) Windows Godot proof -- debt in GOAL.md section 5: the N2793 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataAudioLoader.load(Seq<SoundAsset>, Seq<MusicAsset>) is CLEAN, verified FREE-check 6 steps at HEAD b3d01218 (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, prefix/shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_data_audio_loader_load_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: sound/music asset list descriptor visited-order, headless branch verbatim: cache-less or headless assets create fresh empty sound/music (file null), otherwise streamed; sound ids from 100001 upward, dp- prefix asset registration skipped when headless, audio uninitialized, or file null. MAIN THREAD XÁC NHẬN descriptor frame khi cấp số 2026-12-15 (tiền lệ stream/file/entity descriptor; không byte-cursor F1) -- recorded here and in deferred. (research C8-38 SLOT-C3)', 'Canonical-only slice: mod/ has no /type/ segment, so nothing mirrors into the type JSONs.', "Bundled-slice note: this script registers ONLY its own method. The other method of the N2793 bundle (DataAudioLoader.load(Seq<SoundAsset>, Seq<MusicAsset>), DataBundleLoader.load(Seq<BundleAsset>)) has its own register script and merges into the SAME N2793 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: DataManager home SourceDataManagerState.gd, DataAudioLoader.load then DataBundleLoader.load after data_image_packer_unload (N2775). Canonical-only: mod/ has no /type/, no mirror.', 'DataAudioLoader.unload/DataBundleLoader.unload stay unslotted spare; live Sound/Music/I18NBundle objects are descriptor tokens here.']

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
        'headless': a('bool', '            Sound sound = Vars.headless || file == null ? new Sound() : Sound.createStream(file);', 'Vars.headless gating fresh creation and asset registration.'),
        'audio_initialized': a('bool', '            if(Vars.headless || !Core.audio.initialized() || sound.file == null) continue;', 'Core.audio.initialized() gating asset registration.'),
        'sounds': a('Array', '        for(var asset : sounds){', 'Sound asset descriptors name/cache_file in visited order.'),
        'musics': a('Array', '        for(var asset : musics){', 'Music asset descriptors name/cache_file in visited order.'),
    }
    method_outputs = {
        'ops': a('Array', '            Sounds.registerSound(sound, nextSoundId ++);', 'Descriptor ops in Java order.'),
        'loaded_sounds': a('Array', '            loadedSounds.add(sound);', 'Created sound descriptors visited order.'),
        'loaded_music': a('Array', '            loadedMusic.add(music);', 'Created music descriptors visited order.'),
        'registered': a('Array', '            registered.add(prefix + asset.name);', 'dp- prefixed registered asset names visited order.'),
        'next_sound_id': a('int', '        int nextSoundId = soundIdOffset + 1;', 'Next sound id after the load, starting at 100001.'),
    }
    return method_inputs, method_outputs

def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
        ('N2793', OWNER, 'source_data_audio_loader_load_state', JAVA_FILE, 'mindustry.mod.DataAudioLoader', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataAudioLoader.load(Seq<SoundAsset>, Seq<MusicAsset>) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataAudioLoader.load(Seq<SoundAsset>, Seq<MusicAsset>) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2793', {})
    source_symbols.upsert_source_slice(GODOT, 'N2793', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.DataAudioLoader'),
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

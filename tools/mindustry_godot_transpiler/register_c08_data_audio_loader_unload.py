"""DataAudioLoader.unload() register (N2823, bundled).

DataAudioLoader.unload() (core/src/mindustry/mod/DataAudioLoader.java) is one of the six bundled methods of N2823 (batch C8-69, research C8-40 SLOT-B6, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/eval-result, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.
The generic unload decl line is already an exact_expr of N2754/N2758 (other classes); it is not re-claimed, distinctive body lines anchor this method. load() is the sibling slice in the same home.

NOT a twin-register: CLEAN verified at HEAD 729ab1c5: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2823 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/DataAudioLoader.java.

Bundled-slice note: this script registers ONLY DataAudioLoader.unload(). The other five methods of N2823 have their own register scripts and merge into the SAME N2823 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataAudioLoader.java'
PROOF = '/root/C08DataAudioLoaderUnloadProof'
OWNER = 'SourceDataManagerState.source_data_audio_loader_unload_state'
TESTS = ['test_c08_data_audio_loader_unload_registration', 'test_all_c08_data_audio_loader_unload_input_evidence_is_exact', 'test_data_audio_loader_unload_state', 'test_reference_graph_and_actual_c08_data_audio_loader_unload']
SLICE_SOURCES = ['core/src/mindustry/mod/DataAudioLoader.java']
EXACT_EXPRS = ['        for(var sound : loadedSounds){', '            sound.dispose();', '        for(var music : loadedMusic){', '        if(!Vars.headless){', '           for(String reg : registered){', '               Core.assets.unload(reg);', '        loadedSounds.clear();', '        loadedMusic.clear();', '        registered.clear();']
JAVA_METHOD = 'DataAudioLoader.unload()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataAudioLoader.unload() Windows Godot proof -- debt in GOAL.md section 5: the N2823 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataAudioLoader.unload() is CLEAN, verified at HEAD 729ab1c5: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2823 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/eval-result, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'The other methods of the N2823 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY DataAudioLoader.unload().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2823.', 'The generic unload decl line is already an exact_expr of N2754/N2758 (other classes); it is not re-claimed, distinctive body lines anchor this method. load() is the sibling slice in the same home.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'loaded_sounds': a('Array', '        for(var sound : loadedSounds){', 'Loaded sound descriptors {token, dispose_throws}.'),
        'loaded_music': a('Array', '        for(var music : loadedMusic){', 'Loaded music descriptors {token, dispose_throws}.'),
        'registered': a('Array', '           for(String reg : registered){', 'Registered asset descriptors {name, throws}.'),
        'headless': a('bool', '        if(!Vars.headless){', 'Vars.headless value.')
    }
    method_outputs = {
        'ops': a('Array', '            sound.dispose();', 'Dispose/unregister/unload/clear ops in Java order.'),
        'loaded_sounds_after': a('Array', '        loadedSounds.clear();', 'Cleared on success, original tokens on throw.'),
        'loaded_music_after': a('Array', '        loadedMusic.clear();', 'Cleared on success, original tokens on throw.'),
        'registered_after': a('Array', '        registered.clear();', 'Cleared on success, original names on throw.'),
        'error': a('Variant', '            sound.dispose();', 'Propagating dispose/unload throw descriptor, null normally.'),
        'clears_done': a('bool', '        loadedSounds.clear();', 'Clears run only when nothing throws.')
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
        ('N2823', OWNER, 'source_data_audio_loader_unload_state', JAVA_FILE, 'mindustry.mod.DataAudioLoader', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataAudioLoader.unload() state from DataAudioLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataAudioLoader.unload() state from DataAudioLoader.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2823', {})
    source_symbols.upsert_source_slice(GODOT, 'N2823', dict(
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

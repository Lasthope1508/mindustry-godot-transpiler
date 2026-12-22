"""Save12.readDataPatches(DataInput) register (N2879).

Save12.readDataPatches (core/src/mindustry/io/versions/Save12.java:22-49) is C8-42 SLOT-C4 part 2 (Tier C, split one method per slice, CANONICAL-ONLY).
TWIN-REGISTER approved by Lasthope 2026-12-21 (draft C8-42 SLOT-C4): the declaration, version readInt, Events.fire and state.data.load lines are already exact_exprs of the original owner N2791 (SaveVersion.readDataPatches bundle, same literals); the PatchAsset add line is owned by N2878 (Save11 part 1) and the String name = stream.readUTF(); line by N2778. None of those lines are re-claimed here. This slice claims only the distinctive Save12 lines (Seq assets, patch/image amount loops, len/bytes/readFully at loop indent, width/height comment and readShort, byte[stream.readInt()], ImageAsset add). Register docstring and deferred_exprs record twin-register + N2791 as original owner.
Frame: stream-descriptor (precedent N2791/N2878): version int read and ignored, patch loop int len + byte[len] readFully + PatchAsset UTF-8 string, image loop UTF name + width/height shorts read and ignored + byte[readInt] readFully + ImageAsset over cached bytes; fire DataPatchLoadEvent then state.data.load only when both loops complete. Negative counts skip their loop; negative len throws NegativeArraySizeException, short stream throws EOFException; partial assets kept, no fire/load. PatchAsset path is a random UUID and assetCache.add returns a cache path in Java, so assets carry patch texts and [name, bytes] image pairs. Stem save12_read_data_patches.
FREE-check at HEAD ca89715c: java_method Save12.readDataPatches( 0-hit (SaveVersion.readDataPatches N2791 and Save11.readDataPatches N2878 are different methods), distinctive body literals free at loop indent, shared decl/version/fire/load lines owned by N2791, PatchAsset add by N2878, readUTF name by N2778 (twin approved, not re-claimed), registry stem and GD symbol 0-hit, planned files absent, N2879 free. No shorthand-ported GD function exists.
One slice source for the method itself: core/src/mindustry/io/versions/Save12.java.
CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""

import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/versions/Save12.java'
PROOF = '/root/C08Save12ReadDataPatchesProof'
OWNER = 'SourceSaveIOState.source_save12_read_data_patches_state'
TESTS = ['test_c08_save12_read_data_patches_registration', 'test_all_c08_save12_read_data_patches_input_evidence_is_exact', 'test_save12_read_data_patches_state', 'test_reference_graph_and_actual_c08_save12_read_data_patches']
SLICE_SOURCES = ['core/src/mindustry/io/versions/Save12.java']
EXACT_EXPRS = ['        Seq<DataAsset> assets = new Seq<>();', '        int patchAmount = stream.readInt();', '        for(int i = 0; i < patchAmount; i++){', '            int len = stream.readInt();', '            byte[] bytes = new byte[len];', '            stream.readFully(bytes);', '        int imageAmount = stream.readInt();', '        for(int i = 0; i < imageAmount; i++){', '            //width/height ignored', '            stream.readShort();', '            byte[] bytes = new byte[stream.readInt()];', '            assets.add(new ImageAsset(name, assetCache.add(bytes)));']
JAVA_METHOD = 'Save12.readDataPatches(DataInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Save12.readDataPatches(DataInput) Windows Godot proof -- debt in GOAL.md section 5: the N2879 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21 (draft C8-42 SLOT-C4): decl + version readInt + Events.fire + state.data.load lines are exact_exprs of original owner N2791, PatchAsset add line of N2878, String name = stream.readUTF(); line of N2778; none are re-claimed in N2879, only the distinctive Save12 loop/image lines are claimed. FREE-check at HEAD ca89715c: java_method Save12.readDataPatches( 0-hit, registry stem and GD symbol 0-hit, planned files absent, N2879 free, no shorthand-ported GD function.', 'Frame: stream-descriptor (precedent N2791/N2878): version int read and ignored, patchAmount/imageAmount int counts (negative counts skip their loop, still fire/load), per patch int len (negative throws NegativeArraySizeException) + byte[len] readFully (short stream throws EOFException) + PatchAsset UTF-8 text (malformed becomes U+FFFD, path is a random UUID so texts only), per image UTF name + width/height shorts read and ignored + byte[readInt] (negative throws after the read) + readFully + ImageAsset [name, bytes] (assetCache path deferred); fire then data load only when both loops complete, partial assets kept on throw with no fire/load.', 'CANONICAL-ONLY slice (io/ has no /type/ segment): no mirror contract is created in the type JSONs for N2879.']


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
        'version': a('int', '        stream.readInt(); //version - ignored for now', 'Version int read first and ignored.'),
        'patch_amount': a('int', '        int patchAmount = stream.readInt();', 'Patch count int; negative skips the patch loop.'),
        'patch_entries': a('Array', '            int len = stream.readInt();', 'Per patch {len, bytes}: int len then byte[len] readFully; missing entry is EOF at readInt, short bytes is EOF in readFully.'),
        'image_amount': a('int', '        int imageAmount = stream.readInt();', 'Image count int read after the patch loop; negative skips the image loop.'),
        'image_entries': a('Array', '            String name = stream.readUTF();', 'Per image {name, width, height, len, bytes}: UTF name, width/height shorts ignored, byte[readInt] readFully; missing entry is EOF at readUTF.'),
    }
    method_outputs = {
        'ops': a('Array', '        Events.fire(new DataPatchLoadEvent(assets));', 'Stream reads, asset adds, fire and data load legs in Java evaluation order.'),
        'assets': a('Array', '            assets.add(new ImageAsset(name, assetCache.add(bytes)));', 'Patch texts then [name, bytes] image pairs in read order; partial list kept on throw.'),
        'count': a('int', '        Seq<DataAsset> assets = new Seq<>();', 'Assets added so far across both loops.'),
        'error': a('String', '            byte[] bytes = new byte[stream.readInt()];', 'Empty on completion; NegativeArraySizeException for negative len, EOFException for short stream.'),
        'thrown': a('bool', '            stream.readFully(bytes);', 'True when NegativeArraySize or EOF aborts either loop before fire/load.'),
        'completed': a('bool', '        state.data.load(assets);', 'True only when both loops, fire and data load all complete.'),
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
        ('N2879', OWNER, 'source_save12_read_data_patches_state', JAVA_FILE, 'mindustry.io.versions.Save12', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Save12.readDataPatches(DataInput) state from Save12.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Save12.readDataPatches(DataInput) state from Save12.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2879', {})
    source_symbols.upsert_source_slice(GODOT, 'N2879', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.versions.Save12'),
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

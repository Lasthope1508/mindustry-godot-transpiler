"""Mods.packSprites register (N2824, bundled).

Mods.packSprites(MultiPacker, Seq<Fi>, LoadedMod, boolean, Seq<Future<Runnable>>, ObjectFloatMap<String>) (core/src/mindustry/mod/Mods.java) is one of the four bundled methods of N2824 (batch C8-69, research C8-40 SLOT-B7, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/atlas/dialog, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.
Task futures and the returned pack runnable are descriptors executed in submission order; getPage(file) is a callee-result page descriptor.

NOT a twin-register: CLEAN verified at HEAD 4d3493e4: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2824 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/Mods.java.

Bundled-slice note: this script registers ONLY Mods.packSprites(MultiPacker, Seq<Fi>, LoadedMod, boolean, Seq<Future<Runnable>>, ObjectFloatMap<String>). The other three methods of N2824 have their own register scripts and merge into the SAME N2824 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModsPackSpritesProof'
OWNER = 'SourceModsState.source_mods_pack_sprites_state'
TESTS = ['test_c08_mods_pack_sprites_registration', 'test_all_c08_mods_pack_sprites_input_evidence_is_exact', 'test_mods_pack_sprites_state', 'test_reference_graph_and_actual_c08_mods_pack_sprites']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['    private void packSprites(MultiPacker packer, Seq<Fi> sprites, LoadedMod mod, boolean prefix, Seq<Future<Runnable>> tasks, ObjectFloatMap<String> textureResize){', '        boolean bleed = Core.settings.getBool("linear", true) && !mod.meta.pregenerated;', '        float textureScale = mod.meta.texturescale;', '        for(Fi file : sprites){', '            baseName = file.nameWithoutExtension(),', '            regionName = baseName.contains(".") ? baseName.substring(0, baseName.indexOf(".")) : baseName;', '            if(baseName.isEmpty()) continue; //fixes #11855 in case anyone tries to do it again', '            if(!prefix && !Core.atlas.has(regionName)){', '                Log.warn("Sprite \'@\' in mod \'@\' attempts to override a non-existent sprite.", regionName, mod.name);', '            tasks.add(mainExecutor.submit(() -> {', '                    Pixmap pix = new Pixmap(file.readBytes());', '                    if(bleed){', '                        Pixmaps.bleed(pix, 2);', '                    return () -> {', "                        int hyphen = baseName.indexOf('-');", '                        String fullName = ((prefix && !(hyphen != -1 && baseName.substring(hyphen + 1).startsWith(mod.name + "-"))) ? mod.name + "-" : "") + baseName;', '                        packer.add(getPage(file), fullName, new PixmapRegion(pix));', '                        if(textureScale != 1.0f){', '                            textureResize.put(fullName, textureScale);', '                        pix.dispose();', '                    throw new Exception("Failed to load image " + file + " for mod " + mod.name, e);']
JAVA_METHOD = 'Mods.packSprites(MultiPacker, Seq<Fi>, LoadedMod, boolean, Seq<Future<Runnable>>, ObjectFloatMap<String>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.packSprites(MultiPacker, Seq<Fi>, LoadedMod, boolean, Seq<Future<Runnable>>, ObjectFloatMap<String>) Windows Godot proof -- debt in GOAL.md section 5: the N2824 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.packSprites(MultiPacker, Seq<Fi>, LoadedMod, boolean, Seq<Future<Runnable>>, ObjectFloatMap<String>) is CLEAN, verified at HEAD 4d3493e4: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2824 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/atlas/dialog, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'The other methods of the N2824 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Mods.packSprites(MultiPacker, Seq<Fi>, LoadedMod, boolean, Seq<Future<Runnable>>, ObjectFloatMap<String>).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2824.', 'Task futures and the returned pack runnable are descriptors executed in submission order; getPage(file) is a callee-result page descriptor.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'mod_name': a('String', '    private void packSprites(MultiPacker packer, Seq<Fi> sprites, LoadedMod mod, boolean prefix, Seq<Future<Runnable>> tasks, ObjectFloatMap<String> textureResize){', 'LoadedMod name (mod.name).'),
        'prefix': a('bool', '    private void packSprites(MultiPacker packer, Seq<Fi> sprites, LoadedMod mod, boolean prefix, Seq<Future<Runnable>> tasks, ObjectFloatMap<String> textureResize){', 'Prefix flag.'),
        'linear_setting': a('bool', '        boolean bleed = Core.settings.getBool("linear", true) && !mod.meta.pregenerated;', 'Core.settings linear bool result.'),
        'pregenerated': a('bool', '        boolean bleed = Core.settings.getBool("linear", true) && !mod.meta.pregenerated;', 'mod.meta.pregenerated.'),
        'texture_scale': a('float', '        float textureScale = mod.meta.texturescale;', 'mod.meta.texturescale.'),
        'sprites': a('Array', '        for(Fi file : sprites){', 'Sprite descriptors {file, base_name, atlas_has, page, read_throws, cause}.')
    }
    method_outputs = {
        'ops': a('Array', '            tasks.add(mainExecutor.submit(() -> {', 'Warn/submit/pixmap/bleed/pack/resize/dispose ops in Java order.'),
        'tasks': a('Array', '            tasks.add(mainExecutor.submit(() -> {', 'Submitted task files in order, empty base names skipped.'),
        'texture_resize': a('Dictionary', '                            textureResize.put(fullName, textureScale);', 'textureResize puts, only when scale != 1.'),
        'warnings': a('Array', '                Log.warn("Sprite \'@\' in mod \'@\' attempts to override a non-existent sprite.", regionName, mod.name);', 'Override warnings as [region, mod] pairs.'),
        'atlas_checked': a('Array', '            if(!prefix && !Core.atlas.has(regionName)){', 'Regions whose atlas.has was evaluated (short-circuit pin).'),
        'bleed': a('bool', '        boolean bleed = Core.settings.getBool("linear", true) && !mod.meta.pregenerated;', 'linear && !pregenerated.')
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
        ('N2824', OWNER, 'source_mods_pack_sprites_state', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.packSprites state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.packSprites state from Mods.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2824', {})
    source_symbols.upsert_source_slice(GODOT, 'N2824', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods'),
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

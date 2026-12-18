"""DataManager.regenerateContentSprites(boolean) register (N2858).

DataManager.regenerateContentSprites (core/src/mindustry/mod/DataManager.java:32-163) is C8-41 SLOT-C5 part 2 (Tier C, split one method per slice, CANONICAL-ONLY, last clean C8-41 method).
Frame confirmed by main thread at numbering 2026-12-18 (descriptor file/Pixmap, precedent Pixmap-frame N2761 + file descriptor): descriptor/callee-result only, no F1-F6 body, no twin-register.
Added content, images and headless state arrive as descriptors; hash filtering, generated-image removal, anon MultiPacker saver add/has/get legs, dispose and reload/loadIcon legs are emitted as ops in Java order, not executed against live files/pixmaps. Stem data_manager_regenerate_content_sprites.
The anon MultiPacker overrides add/has/has/get/get inside the body are evidence only, no separate credit.

NOT a twin-register: CLEAN verified at HEAD 8ccb8c14: java_method prefix DataManager.regenerateContentSprites( 0-hit, distinctive body literals 0-hit in ledger exact_exprs (generic cont.loadIcon(); owned by N2823 is not re-claimed), registry stem and GD symbol 0-hit, N2858 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/DataManager.java.
CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataManager.java'
PROOF = '/root/C08DataManagerRegenerateContentSpritesProof'
OWNER = 'SourceDataManagerState.source_data_manager_regenerate_content_sprites_state'
TESTS = ['test_c08_data_manager_regenerate_content_sprites_registration', 'test_all_c08_data_manager_regenerate_content_sprites_input_evidence_is_exact', 'test_data_manager_regenerate_content_sprites_state', 'test_reference_graph_and_actual_c08_data_manager_regenerate_content_sprites']
SLICE_SOURCES = ['core/src/mindustry/mod/DataManager.java']
EXACT_EXPRS = ['    public void regenerateContentSprites(boolean forcePack){', '        var allContent = patcher.getAddedContent();', '        //TODO: what to do when headless (server?)', '        if(allContent.isEmpty()){', '            if(forcePack) reloadImages();', '            return;', '        Seq<UnlockableContent> contentToPack = allContent.select(c -> c instanceof UnlockableContent && c.minfo.asset != null).as();', '        ObjectSet<String> existingContentHashes = new ObjectSet<>();', '        ObjectSet<String> imagesWithHashes = new ObjectSet<>();', '        ObjectMap<UnlockableContent, String> hashes = new ObjectMap<>();', '        //store hashes based on JSON contents', '        for(var content : contentToPack){', '            String hash = content.minfo.asset.hashData();', '            hashes.put(content, hash);', '            existingContentHashes.add(hash);', '        var images = getImages();', '        images.removeAll(i -> {', '            if(i.isGenerated()){', '                Fi file = new Fi(i.path);', '                String imageToContentHash = file.parent().name();', '                imagesWithHashes.add(imageToContentHash);', "                //don't remove images that correspond to content that exists with that hash", '                return !existingContentHashes.contains(imageToContentHash);', '            return false;', '        });', "        //remove content that doesn't need to be packed", '        contentToPack.removeAll(u -> imagesWithHashes.contains(hashes.get(u)));', '        ObjectMap<String, ImageAsset> imageMap = new ObjectMap<>();', '        for(var image : images){', '            imageMap.put(DataImagePacker.regionPrefix + image.name, image);', '        int[] packed = {0};', '        ObjectMap<String, PixmapRegion> imagePixmaps = new ObjectMap<>();', '        PixmapRegion error = new PixmapRegion(Pixmaps.blankPixmap());', '        UnlockableContent[] currentContent = {null};', '        String[] currentHash = {null};', '        MultiPacker saver = new MultiPacker(false){', '            @Override', '            public void add(PageType type, String name, PixmapRegion region, int[] splits, int[] pads){', '                try{', '                    if(region.pixmap.width > 2000) throw new IllegalArgumentException("Max image size exceeded");', '                    //strip duplicate prefix', '                    if(name.startsWith(DataImagePacker.regionPrefix)) name = name.substring(DataImagePacker.regionPrefix.length());', '                    String path = "generated/" + currentHash[0] + "/" + name + ".png";', '                    ImageAsset newImage = new ImageAsset();', '                    newImage.setPath(path);', '                    //it would be nice to do this async, but the pixmap typically gets disposed right after add() exist', '                    byte[] bytes = PixmapIO.writePngBytes(region.pixmap);', '                    newImage.updateData(bytes);', '                    images.add(newImage);', '                    packed[0] ++;', '                    Log.err("Failed to pack image " + name, e);', '            public boolean has(String name){', '                return imageMap.containsKey(name);', '            public boolean has(PageType type, String name){', '                return has(name);', '            public @Nullable PixmapRegion get(TextureRegion region){', '                return get(((AtlasRegion)region).name);', '            public PixmapRegion get(String name){', '                var pix = imagePixmaps.get(name);', '                if(pix != null) return pix;', '                var image = imageMap.get(name);', '                if(image == null) return error;', '                    var result = new PixmapRegion(new Pixmap(image.getCacheFileNoNull()));', '                    imagePixmaps.put(name, result);', '                    return result;', '                    Log.err("Failed loading image: " + image.path, e);', '                    imagePixmaps.put(name, error);', '                    return error;', '            currentContent[0] = content;', '            currentHash[0] = hashes.get(content);', '            try{', '               content.createIcons(saver);', '                Log.err(e);', '        imagePixmaps.each((key, val) -> val.pixmap.dispose());', '        error.pixmap.dispose();', '        if(packed[0] > 0 || forcePack){', '            reloadImages();', '            if(!Vars.headless){', '                for(var cont : contentToPack){', '                    try{', '                        cont.loadIcon();', '                        cont.load();', '                        Log.err("Failed to load icons for " + cont, e);']
JAVA_METHOD = 'DataManager.regenerateContentSprites(boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataManager.regenerateContentSprites(boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2858 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataManager.regenerateContentSprites is CLEAN, verified at HEAD 8ccb8c14: java_method prefix DataManager.regenerateContentSprites( 0-hit, distinctive body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2858 free. No twin-register needed; generic cont.loadIcon(); owned by N2823 is not re-claimed.', 'Frame confirmed by main thread at numbering 2026-12-18 (descriptor file/Pixmap, precedent Pixmap-frame N2761 + file descriptor): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'Added content, images and headless are descriptors; hash filter, generated removal, saver add/has/get, dispose and reload/loadIcon legs are ops in Java order. Anon MultiPacker overrides are evidence only, no separate credit. Stem data_manager_regenerate_content_sprites.', 'CANONICAL-ONLY slice (no java_source under /type/): no mirror contract is created in the type JSONs for N2858.']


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
        'force_pack': a('bool', '            if(forcePack) reloadImages();', 'Force-pack flag; reloads on empty added content and after packing even when packed is 0.'),
        'added_content': a('Array', '        var allContent = patcher.getAddedContent();', 'patcher.getAddedContent() descriptors {name, is_unlockable, has_asset, hash, create_icons_ops, load_icon_throws, load_throws}; create_icons_ops are saver calls in order.'),
        'images': a('Array', '        var images = getImages();', 'getImages() descriptors {name, path, pixmap_throws}; isGenerated is path prefix generated/, parent segment is the content hash.'),
        'headless': a('bool', '            if(!Vars.headless){', 'Vars.headless; loadIcon/load legs only run when false.'),
    }
    method_outputs = {
        'ops': a('Array', '        MultiPacker saver = new MultiPacker(false){', 'Hash filter, image removal, saver add/has/get, dispose, reload and loadIcon ops in Java evaluation order.'),
        'packed': a('int', '        int[] packed = {0};', 'Successful saver add count; width>2000 and writePngBytes throws are caught inside add and do not increment.'),
        'images': a('Array', '                    images.add(newImage);', 'Image descriptors after stale generated removal and saver-add appends.'),
        'content_to_pack': a('Array', '        contentToPack.removeAll(u -> imagesWithHashes.contains(hashes.get(u)));', 'Content names left to pack after unlockable/asset select and already-generated hash removal.'),
        'early_return': a('bool', '            return;', 'True only on the empty added-content early return.'),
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
        ('N2858', OWNER, 'source_data_manager_regenerate_content_sprites_state', JAVA_FILE, 'mindustry.mod.DataManager', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataManager.regenerateContentSprites(boolean) state from DataManager.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataManager.regenerateContentSprites(boolean) state from DataManager.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2858', {})
    source_symbols.upsert_source_slice(GODOT, 'N2858', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.DataManager'),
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

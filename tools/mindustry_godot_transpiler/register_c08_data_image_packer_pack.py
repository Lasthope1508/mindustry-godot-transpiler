"""DataImagePacker.pack(Seq<ImageAsset>) (N2841, SLOT-C9 part 2).

DataImagePacker.pack(Seq<ImageAsset>) is the sole method of N2841 (research C8-40 SLOT-C9 split one method per slice by main thread; GameService.registerEvents was N2840; canonical-only -- no /type/ source, nothing mirrors).

Frame: Pixmap descriptor confirmed by main thread at numbering N2841 per precedents N2761 Pixmap-frame, N2773, N2801, N2812; image/packer/atlas/reserve inputs and error legs are descriptor values, no live Pixmap/Texture object is ported; no F1-F6, no twin-register. The patchAtlas null-check line already owned by N2775 (unload) is a descriptor result here, not re-claimed as exact_expr.

FREE-check 6 steps at HEAD 1f45c8b7 (2026-12-18): java_method exact + prefix DataImagePacker.pack( + shorthand/bare 0-hit, distinctive body lines 0-hit in ledger exact_exprs (only the generic patchAtlas null-check owned by N2775, excluded), registry stem data_image_packer_pack 0-hit (unload sibling only), planned files absent, GD symbol 0-hit, N2841 free, ledger 2304 / registry 22082 before slice. No twin.

GD home per draft stem: SourceDataManagerState.gd in Java order (pack 27 before unload 171). Canonical-only: no /type/ source, no mirror. Pins: unload-then-empty early return, PNG size-probe short-circuits (header/type/width, height unchecked when width<=0, cache-null/error ignored), int area sum, nextPowerOfTwo target and clamp 128..min(4096,maxTextureSize), anyEnv contains short-circuit with reserve find always evaluated, generated priority with pending same-name dropped, env pack skip after failedEnv still disposing, pack throw skips dispose, one-page message sets failedEnv even from main packer, invalid image log, env warn dimensions, linear filter default !mobile, reserve region offsets/truncation/splits, printStats call, forceDispose order, core atlas textures+regionMap merge only.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataImagePacker.java'
PROOF = '/root/C08DataImagePackerPackProof'
OWNER = 'SourceDataManagerState.source_data_image_packer_pack_state'
PREFIX = 'source_data_image_packer_pack_state'
TESTS = ['test_c08_data_image_packer_pack_registration', 'test_all_c08_data_image_packer_pack_input_evidence_is_exact', 'test_data_image_packer_pack_state', 'test_reference_graph_and_actual_c08_data_image_packer_pack']
SLICE_SOURCES = ['core/src/mindustry/mod/DataImagePacker.java']
EXACT_EXPRS = ['    public void pack(Seq<ImageAsset> images){', '            unload();', '        if(images.isEmpty()) return;', '        Time.mark();', '        AtomicInteger totalSumArea = new AtomicInteger(), maxSize = new AtomicInteger();', '        var sizeTasks = new Seq<Future<?>>();', '        for(var image : images){', '            sizeTasks.add(Vars.mainExecutor.submit(() -> {', '                    try(DataInputStream in = new DataInputStream(image.getCacheFile().read())){', '                        long header = in.readLong();', '                        if(header != 0x89504e470d0a1a0aL) return; //not a PNG', '                        in.readInt(); //length', '                        int type = in.readInt(); //chunk type', '                        if(type != 0x49484452) return; //no HDR', '                        int width = in.readInt();', '                        int height = in.readInt();', '                        if(width <= 0 || height <= 0) return; //negative size', '                        totalSumArea.addAndGet(width * height);', '                        synchronized(maxSize){', '                            maxSize.set(Math.max(maxSize.get(), Math.max(width, height)));', '                }catch(Exception ignored){}', '            }));', '        Threads.awaitAll(sizeTasks);', '        int targetPower = Mathf.nextPowerOfTwo((int)(Mathf.sqrt(totalSumArea.get()) * 1.35f));', '        int targetSize = Mathf.clamp(Math.max(targetPower, maxSize.get()), 128, Math.min(4096, Vars.maxTextureSize));', '        PixmapPacker packer = new PixmapPacker(targetSize, targetSize, 2, true);', '        //env regions are packed onto a special reserved region', '        boolean anyEnv = images.contains(p -> p.path.contains("blocks/environment/"));', '        TextureRegion envReserveRegion = Core.atlas.find("data-patch-reserved-env");', '        PixmapPacker envPacker = anyEnv ? new PixmapPacker(envReserveRegion.width, envReserveRegion.height, 2, true) : null;', '        Seq<ImageAsset> toPack = new Seq<>(), pending = new Seq<>();', '        ObjectSet<String> generatedNames = new ObjectSet<>();', '        //this makes sure that generated images are prioritized', '            if(image.isGenerated()){', '                generatedNames.add(image.name);', '                toPack.add(image);', '                pending.add(image);', '        for(var image : pending){', '            if(!generatedNames.contains(image.name)){', '        AtomicBoolean failedEnv = new AtomicBoolean();', '        var tasks = new Seq<Future<?>>();', '        for(var image : toPack){', '            tasks.add(Vars.mainExecutor.submit(() -> {', '                Fi cacheFile = image.getCacheFile();', '                //logged elsewhere', '                if(cacheFile == null) return;', '                    Pixmap pixmap = new Pixmap(cacheFile);', '                    String name = regionPrefix + image.name;', '                    if(anyEnv && image.path.contains("blocks/environment/")){', '                        if(!failedEnv.get()) envPacker.pack(name, pixmap);', '                        packer.pack(name, pixmap);', '                    pixmap.dispose();', '                }catch(Throwable e){', '                    if(e instanceof ArcRuntimeException && e.getMessage().contains("one page")){', '                        failedEnv.set(true);', '                        Log.err("Invalid patch image: " + image.path, e);', '        Threads.awaitAll(tasks);', '        if(envPacker != null && failedEnv.get()){', '            Log.warn("[Patch Atlas] Unable to fit all environment images into a " + envPacker.getPageWidth() + "x" + envPacker.getPageHeight() + " page. Reduce the size or number of images.");', '        TextureFilter filter = Core.settings.getBool("linear", !Vars.mobile) ? TextureFilter.linear : TextureFilter.nearest;', '        patchAtlas = packer.generateTextureAtlas(filter, filter, false);', '        if(envPacker != null && envPacker.getPages().size > 0){', "            //directly update existing atlas page's reserved region", '            var page = envPacker.getPages().first();', '            envReserveRegion.texture.draw(page.getPixmap(), envReserveRegion.getX(), envReserveRegion.getY());', '            //manually add rects to the patch atlas with texture and offsets based on env atlas', '            for(String name : page.addedRects){', '                PixmapPackerRect rect = page.rects.get(name);', '                TextureAtlas.AtlasRegion region = new TextureAtlas.AtlasRegion(envReserveRegion.texture, (int)rect.x + envReserveRegion.getX(), (int)rect.y + envReserveRegion.getY(), (int)rect.width, (int)rect.height);', '                if(rect.splits != null){', '                    region.splits = rect.splits;', '                    region.pads = rect.pads;', '                region.name = name;', '                region.offsetX = rect.offsetX;', '                region.offsetY = (int)(rect.originalHeight - rect.height - rect.offsetY);', '                region.originalWidth = rect.originalWidth;', '                region.originalHeight = rect.originalHeight;', '                patchAtlas.getRegions().add(region);', '                patchAtlas.getRegionMap().put(name, region);', '        printStats(packer, envPacker);', '        packer.forceDispose();', '        //textures are never updated, so force disposal', '        if(envPacker != null) envPacker.forceDispose();', '        Core.atlas.getTextures().addAll(patchAtlas.getTextures());', '        Core.atlas.getRegionMap().putAll(patchAtlas.getRegionMap());', "        //getRegions is intentionally not modified, it's a hassle to manage, O(n) to unapply, and not used anywhere important. there's no point.", "        //the drawable map isn't used, and thus not modified either", '        Log.debug("[Patch Atlas] Time to pack: @ms", Time.elapsed());']
JAVA_METHOD = 'DataImagePacker.pack(Seq<ImageAsset>)'
JAVA_CLASS = 'mindustry.mod.DataImagePacker'
DEFERRED = ['DataImagePacker.pack(Seq<ImageAsset>) Windows Godot proof -- debt in GOAL.md section 5: the N2841 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataImagePacker.pack(Seq<ImageAsset>) FREE-check: FREE-check 6 steps at HEAD 1f45c8b7 (2026-12-18): java_method exact + prefix + shorthand 0-hit, distinctive body lines 0-hit in ledger exact_exprs (patchAtlas null-check owned by N2775 excluded, not re-claimed), registry stem 0-hit, planned files absent, GD symbol 0-hit, N2841 free. No twin.', 'Frame: Pixmap descriptor confirmed by main thread at numbering N2841 per precedents N2761/N2773/N2801/N2812; SLOT-C9 split one method per slice; descriptor values only, no live Pixmap/Texture ported; no F1-F6, no twin-register. Canonical-only: no /type/ source, no mirror.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceDataManagerState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'DataImagePacker.pack(Seq<ImageAsset>) live side effects are descriptor values only; executor task bodies evaluated in supplied order, printStats body waits for SLOT-B19.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'context': a('Dictionary', '    public void pack(Seq<ImageAsset> images){', 'Source-backed DataImagePacker.pack(Seq<ImageAsset>) field context.')
    }
    method_outputs = {
        'ops': a('Array', '        Time.mark();', 'Source-backed DataImagePacker.pack(Seq<ImageAsset>) field ops.'),
        'patch_atlas': a('Dictionary', '        patchAtlas = packer.generateTextureAtlas(filter, filter, false);', 'Source-backed DataImagePacker.pack(Seq<ImageAsset>) field patch_atlas.'),
        'to_pack': a('Array', '        Seq<ImageAsset> toPack = new Seq<>(), pending = new Seq<>();', 'Source-backed DataImagePacker.pack(Seq<ImageAsset>) field to_pack.'),
        'failed_env': a('bool', '                        failedEnv.set(true);', 'Source-backed DataImagePacker.pack(Seq<ImageAsset>) field failed_env.')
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
    entries = [('N2841', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2841', {})
    source_symbols.upsert_source_slice(GODOT, 'N2841', dict(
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

"""Mods.loadAsync() register (N2854).

Mods.loadAsync (core/src/mindustry/mod/Mods.java:144-348) is C8-41 SLOT-C3 part 2 (Tier C, split one method per slice, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-18 (descriptor file, precedent file-descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.
Mods/tasks/atlas regions/content arrive as descriptors; packSprites/eachEnabled/waitForMain/packer/atlas legs are emitted as ops in Java order, not executed against live textures. The anonymous TextureAtlas overrides (white/find/isFound/find-def/has/getPixmap x7) and the flush getPixmap override are evidence inside this slice only, modeled as shadow-atlas probe results, with no separate credit.

NOT a twin-register: CLEAN verified at HEAD 9caaaf70: java_method prefix Mods.loadAsync( 0-hit (only sibling loadSync owned by N2774), distinctive body literals 0-hit in ledger exact_exprs (generic decl/try/@Override lines owned by N2813/N2807/N2852/N2669/N2789/N2851/N2812/N2771/N2850 are not re-claimed), registry stem and GD symbol 0-hit, N2854 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/Mods.java.
CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModsLoadAsyncProof'
OWNER = 'SourceModsState.source_mods_load_async_state'
TESTS = ['test_c08_mods_load_async_registration', 'test_all_c08_mods_load_async_input_evidence_is_exact', 'test_mods_load_async_state', 'test_reference_graph_and_actual_c08_mods_load_async']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['        if(!mods.contains(LoadedMod::enabled)) return;', '        long startTime = Time.millis();', '        MultiPacker packer = new MultiPacker();', '        var textureResize = new ObjectFloatMap<String>();', '        int[] totalSprites = {0};', '        var tasks = new Seq<Future<Runnable>>();', '            Seq<Fi> sprites = mod.root.child("sprites").findAll(f -> f.extension().equals("png"));', '            Seq<Fi> overrides = mod.root.child("sprites-override").findAll(f -> f.extension().equals("png"));', '            if(sprites.isEmpty() && overrides.isEmpty()) return;', '            packSprites(packer, sprites, mod, true, tasks, textureResize);', '            packSprites(packer, overrides, mod, false, tasks, textureResize);', '            if(mod.main != null) mod.main.packSprites(packer);', '            Log.debug("Packed @ images for mod \'@\'.", sprites.size + overrides.size, mod.meta.name);', '            totalSprites[0] += sprites.size + overrides.size;', '        if(tasks.isEmpty()) return;', '        for(var result : tasks){', '                var packRun = result.get();', "                if(packRun != null){ //can be null for very strange reasons, ignore if that's the case", '                        packRun.run();', '                    }catch(Exception e){ //the image can fail to fit in the spritesheet', '                        Log.err("Failed to fit image into the spritesheet, skipping.");', '            }catch(Exception e){ //this means loading the image failed, log it and move on', '                Log.err(e);', '        Log.debug("Total sprites: @", totalSprites[0]);', '        TextureFilter filter = Core.settings.getBool("linear", true) ? TextureFilter.linear : TextureFilter.nearest;', '        class RegionEntry{', '            String name;', '            PixmapRegion region;', '            int[] splits, pads;', '            RegionEntry(String name, PixmapRegion region, int[] splits, int[] pads){', '                this.name = name;', '                this.region = region;', '                this.splits = splits;', '                this.pads = pads;', '        Seq<RegionEntry>[] entries = new Seq[PageType.all.length];', '        for(int i = 0; i < PageType.all.length; i++){', '            entries[i] = new Seq<>();', '        ObjectMap<Texture, PageType> pageTypes = ObjectMap.of(', '        Core.atlas.find("white").texture, PageType.main,', '        Core.atlas.find("stone1").texture, PageType.environment,', '        Core.atlas.find("whiteui").texture, PageType.ui,', '        Core.atlas.find("rubble-1-0").texture, PageType.rubble', '        for(AtlasRegion region : Core.atlas.getRegions()){', '            PageType type = pageTypes.get(region.texture, PageType.main);', '            if(!packer.has(type, region.name)){', '                entries[type.ordinal()].add(new RegionEntry(region.name, Core.atlas.getPixmap(region), region.splits, region.pads));', '            var rects = entries[i];', '            var type = PageType.all[i];', '            rects.sort(Structs.comparingInt(o -> -Math.max(o.region.width, o.region.height)));', '            for(var entry : rects){', '                packer.add(type, entry.name, entry.region, entry.splits, entry.pads);', '        Pixmap[] whitePixmap = {null};', '        Texture[] whiteTex = {null};', '        waitForMain(() -> {', '            whitePixmap[0] = Pixmaps.blankPixmap();', '            whiteTex[0] = new Texture(whitePixmap[0]);', '            var whiteRegion = new AtlasRegion(whiteTex[0], 0, 0, 1, 1);', '            Core.atlas.dispose();', '            var shadow = Core.atlas;', '            Core.atlas = new TextureAtlas(){', '                    error = shadow.find("error");', '                public AtlasRegion white(){', '                    return whiteRegion;', '                public AtlasRegion find(String name){', '                    var base = packer.getPacked(name);', '                    if(base != null){', '                        var reg = new AtlasRegion(shadow.find(name).texture, base.x, base.y, base.width, base.height);', '                        reg.name = name;', '                        reg.pixmapRegion = base;', '                        return reg;', '                    return shadow.find(name);', '                public boolean isFound(TextureRegion region){', '                    return region != shadow.find("error");', '                public TextureRegion find(String name, TextureRegion def){', '                    return !has(name) ? def : find(name);', '                public boolean has(String s){', '                    return shadow.has(s) || packer.getPacked(s) != null;', '                public PixmapRegion getPixmap(AtlasRegion region){', '                    PixmapRegion out = packer.getPacked(region.name);', '                    if(out == null) return packer.getPacked("error");', '                    return out;', '        for(Seq<Content> arr : content.getContentMap()){', '            arr.each(c -> {', '                if(c instanceof UnlockableContent u && c.minfo.mod != null){', '                    u.load();', '                    u.loadIcon();', '                    if(u.generateIcons && !c.minfo.mod.meta.pregenerated){', '                        u.createIcons(packer);', '            whitePixmap[0].dispose();', '            whiteTex[0].dispose();', '            Core.atlas = packer.flush(filter, new TextureAtlas(){', '                    var other = super.getPixmap(region);', '                    if(other.pixmap.isDisposed()){', '                        throw new RuntimeException("Calling getPixmap outside of createIcons is not supported!");', '                    return other;', '            textureResize.each(e -> Core.atlas.find(e.key).scale = e.value);', '            Core.atlas.setErrorRegion("error");', '            Log.debug("Total pages: @", Core.atlas.getTextures().size);', '            packer.printStats();', '            Events.fire(new AtlasPackEvent(packer));', '            packer.dispose();', '            Log.debug("Total time to pack and generate sprites: @ms", Time.timeSinceMillis(startTime));']
JAVA_METHOD = 'Mods.loadAsync()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.loadAsync() Windows Godot proof -- debt in GOAL.md section 5: the N2854 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.loadAsync is CLEAN, verified at HEAD 9caaaf70: java_method prefix 0-hit (sibling loadSync owned by N2774), distinctive body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2854 free. No twin-register needed; generic decl/try/@Override lines owned by other slices are not re-claimed.', 'Frame confirmed by main thread at numbering 2026-12-18 (descriptor file, precedent file-descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'Mods/tasks/atlas/content are descriptors; packSprites/eachEnabled/waitForMain/packer/atlas legs are ops in Java order. Anonymous TextureAtlas overrides (white/find/isFound/find-def/has/getPixmap) and flush getPixmap are evidence only, modeled as probe results, no separate credit.', 'CANONICAL-ONLY slice (no java_source under /type/): no mirror contract is created in the type JSONs for N2854.']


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
        'mods': a('Array', '        eachEnabled(mod -> {', 'LoadedMod descriptors {name, enabled, sprites, overrides, has_main} in mods order.'),
        'tasks': a('Array', '        for(var result : tasks){', 'Pack task descriptors {get_throws, pack_null, run_throws} in submission order.'),
        'linear_setting': a('bool', '        TextureFilter filter = Core.settings.getBool("linear", true) ? TextureFilter.linear : TextureFilter.nearest;', 'Core.settings.getBool("linear", true) result.'),
        'page_type_textures': a('Dictionary', '        ObjectMap<Texture, PageType> pageTypes = ObjectMap.of(', 'Texture token to PageType name for white/stone1/whiteui/rubble textures.'),
        'atlas_regions': a('Array', '        for(AtlasRegion region : Core.atlas.getRegions()){', 'Atlas region descriptors {name, texture, width, height, splits, pads}.'),
        'packed_names': a('Array', '            if(!packer.has(type, region.name)){', 'Region names packer.has already reports (mod sprites).'),
        'packed_regions': a('Dictionary', '                    var base = packer.getPacked(name);', 'packer.getPacked results by name: [x, y, width, height].'),
        'shadow_textures': a('Dictionary', '                        var reg = new AtlasRegion(shadow.find(name).texture, base.x, base.y, base.width, base.height);', 'shadow.find(name).texture token by region name.'),
        'shadow_has': a('Array', '                    return shadow.has(s) || packer.getPacked(s) != null;', 'Names shadow.has reports true.'),
        'probe_names': a('Array', '                public AtlasRegion find(String name){', 'Names probed through the shadow atlas find/has/getPixmap legs.'),
        'probe_regions': a('Array', '                public boolean isFound(TextureRegion region){', 'Region descriptors {name, is_error} probed through isFound.'),
        'content_map': a('Array', '        for(Seq<Content> arr : content.getContentMap()){', 'Content descriptors per type array {name, unlockable, has_mod, generate_icons, pregenerated}.'),
        'texture_resize': a('Dictionary', '            textureResize.each(e -> Core.atlas.find(e.key).scale = e.value);', 'textureResize entries name to scale.'),
        'atlas_textures_size': a('int', '            Log.debug("Total pages: @", Core.atlas.getTextures().size);', 'Core.atlas.getTextures().size after flush.'),
        'time_since_ms': a('int', '            Log.debug("Total time to pack and generate sprites: @ms", Time.timeSinceMillis(startTime));', 'Time.timeSinceMillis(startTime) result.'),
        'flush_pixmap_disposed': a('bool', '                    if(other.pixmap.isDisposed()){', 'super.getPixmap(region).pixmap.isDisposed() for the flush atlas probe.'),
    }
    method_outputs = {
        'ops': a('Array', '        long startTime = Time.millis();', 'Callee, log and atlas ops in Java evaluation order.'),
        'returned_early': a('bool', '        if(!mods.contains(LoadedMod::enabled)) return;', 'True when a Java return leg is taken.'),
        'stage': a('String', '        if(tasks.isEmpty()) return;', 'Return stage: no_enabled / no_tasks / done.'),
        'total_sprites': a('int', '            totalSprites[0] += sprites.size + overrides.size;', 'totalSprites[0] accumulator.'),
        'filter': a('Variant', '        TextureFilter filter = Core.settings.getBool("linear", true) ? TextureFilter.linear : TextureFilter.nearest;', 'linear/nearest, null on early return.'),
        'entries': a('Dictionary', '            entries[i] = new Seq<>();', 'Region names per PageType after size sort, in packer.add order.'),
        'shadow_results': a('Array', '                public AtlasRegion white(){', 'Shadow atlas probe results (white/find/has/isFound/getPixmap).'),
        'total_pages': a('Variant', '            Log.debug("Total pages: @", Core.atlas.getTextures().size);', 'Total pages logged, null on early return.'),
        'total_time_ms': a('Variant', '            Log.debug("Total time to pack and generate sprites: @ms", Time.timeSinceMillis(startTime));', 'Total time logged, null on early return.'),
        'flush_get_pixmap': a('Variant', '                        throw new RuntimeException("Calling getPixmap outside of createIcons is not supported!");', 'Flush atlas getPixmap probe result or throw message.'),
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
        ('N2854', OWNER, 'source_mods_load_async_state', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.loadAsync() state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.loadAsync() state from Mods.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2854', {})
    source_symbols.upsert_source_slice(GODOT, 'N2854', dict(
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

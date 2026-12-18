import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsLoadAsyncProof.gd'

PROOF_KEYS = ['load_async_no_enabled', 'load_async_pack_mods', 'load_async_no_tasks', 'load_async_task_errors', 'load_async_entries_sort', 'load_async_shadow_atlas', 'load_async_content_icons', 'load_async_flush']

EXPECTED_EXPRS = ['        if(!mods.contains(LoadedMod::enabled)) return;', '        long startTime = Time.millis();', '        MultiPacker packer = new MultiPacker();', '        var textureResize = new ObjectFloatMap<String>();', '        int[] totalSprites = {0};', '        var tasks = new Seq<Future<Runnable>>();', '            Seq<Fi> sprites = mod.root.child("sprites").findAll(f -> f.extension().equals("png"));', '            Seq<Fi> overrides = mod.root.child("sprites-override").findAll(f -> f.extension().equals("png"));', '            if(sprites.isEmpty() && overrides.isEmpty()) return;', '            packSprites(packer, sprites, mod, true, tasks, textureResize);', '            packSprites(packer, overrides, mod, false, tasks, textureResize);', '            if(mod.main != null) mod.main.packSprites(packer);', '            Log.debug("Packed @ images for mod \'@\'.", sprites.size + overrides.size, mod.meta.name);', '            totalSprites[0] += sprites.size + overrides.size;', '        if(tasks.isEmpty()) return;', '        for(var result : tasks){', '                var packRun = result.get();', "                if(packRun != null){ //can be null for very strange reasons, ignore if that's the case", '                        packRun.run();', '                    }catch(Exception e){ //the image can fail to fit in the spritesheet', '                        Log.err("Failed to fit image into the spritesheet, skipping.");', '            }catch(Exception e){ //this means loading the image failed, log it and move on', '                Log.err(e);', '        Log.debug("Total sprites: @", totalSprites[0]);', '        TextureFilter filter = Core.settings.getBool("linear", true) ? TextureFilter.linear : TextureFilter.nearest;', '        class RegionEntry{', '            String name;', '            PixmapRegion region;', '            int[] splits, pads;', '            RegionEntry(String name, PixmapRegion region, int[] splits, int[] pads){', '                this.name = name;', '                this.region = region;', '                this.splits = splits;', '                this.pads = pads;', '        Seq<RegionEntry>[] entries = new Seq[PageType.all.length];', '        for(int i = 0; i < PageType.all.length; i++){', '            entries[i] = new Seq<>();', '        ObjectMap<Texture, PageType> pageTypes = ObjectMap.of(', '        Core.atlas.find("white").texture, PageType.main,', '        Core.atlas.find("stone1").texture, PageType.environment,', '        Core.atlas.find("whiteui").texture, PageType.ui,', '        Core.atlas.find("rubble-1-0").texture, PageType.rubble', '        for(AtlasRegion region : Core.atlas.getRegions()){', '            PageType type = pageTypes.get(region.texture, PageType.main);', '            if(!packer.has(type, region.name)){', '                entries[type.ordinal()].add(new RegionEntry(region.name, Core.atlas.getPixmap(region), region.splits, region.pads));', '            var rects = entries[i];', '            var type = PageType.all[i];', '            rects.sort(Structs.comparingInt(o -> -Math.max(o.region.width, o.region.height)));', '            for(var entry : rects){', '                packer.add(type, entry.name, entry.region, entry.splits, entry.pads);', '        Pixmap[] whitePixmap = {null};', '        Texture[] whiteTex = {null};', '        waitForMain(() -> {', '            whitePixmap[0] = Pixmaps.blankPixmap();', '            whiteTex[0] = new Texture(whitePixmap[0]);', '            var whiteRegion = new AtlasRegion(whiteTex[0], 0, 0, 1, 1);', '            Core.atlas.dispose();', '            var shadow = Core.atlas;', '            Core.atlas = new TextureAtlas(){', '                    error = shadow.find("error");', '                public AtlasRegion white(){', '                    return whiteRegion;', '                public AtlasRegion find(String name){', '                    var base = packer.getPacked(name);', '                    if(base != null){', '                        var reg = new AtlasRegion(shadow.find(name).texture, base.x, base.y, base.width, base.height);', '                        reg.name = name;', '                        reg.pixmapRegion = base;', '                        return reg;', '                    return shadow.find(name);', '                public boolean isFound(TextureRegion region){', '                    return region != shadow.find("error");', '                public TextureRegion find(String name, TextureRegion def){', '                    return !has(name) ? def : find(name);', '                public boolean has(String s){', '                    return shadow.has(s) || packer.getPacked(s) != null;', '                public PixmapRegion getPixmap(AtlasRegion region){', '                    PixmapRegion out = packer.getPacked(region.name);', '                    if(out == null) return packer.getPacked("error");', '                    return out;', '        for(Seq<Content> arr : content.getContentMap()){', '            arr.each(c -> {', '                if(c instanceof UnlockableContent u && c.minfo.mod != null){', '                    u.load();', '                    u.loadIcon();', '                    if(u.generateIcons && !c.minfo.mod.meta.pregenerated){', '                        u.createIcons(packer);', '            whitePixmap[0].dispose();', '            whiteTex[0].dispose();', '            Core.atlas = packer.flush(filter, new TextureAtlas(){', '                    var other = super.getPixmap(region);', '                    if(other.pixmap.isDisposed()){', '                        throw new RuntimeException("Calling getPixmap outside of createIcons is not supported!");', '                    return other;', '            textureResize.each(e -> Core.atlas.find(e.key).scale = e.value);', '            Core.atlas.setErrorRegion("error");', '            Log.debug("Total pages: @", Core.atlas.getTextures().size);', '            packer.printStats();', '            Events.fire(new AtlasPackEvent(packer));', '            packer.dispose();', '            Log.debug("Total time to pack and generate sprites: @ms", Time.timeSinceMillis(startTime));']

INPUT_SYMBOLS = ['source_mods_load_async_state_input.mods', 'source_mods_load_async_state_input.tasks', 'source_mods_load_async_state_input.linear_setting', 'source_mods_load_async_state_input.page_type_textures', 'source_mods_load_async_state_input.atlas_regions', 'source_mods_load_async_state_input.packed_names', 'source_mods_load_async_state_input.packed_regions', 'source_mods_load_async_state_input.shadow_textures', 'source_mods_load_async_state_input.shadow_has', 'source_mods_load_async_state_input.probe_names', 'source_mods_load_async_state_input.probe_regions', 'source_mods_load_async_state_input.content_map', 'source_mods_load_async_state_input.texture_resize', 'source_mods_load_async_state_input.atlas_textures_size', 'source_mods_load_async_state_input.time_since_ms', 'source_mods_load_async_state_input.flush_pixmap_disposed', 'source_mods_load_async_state_result.ops', 'source_mods_load_async_state_result.returned_early', 'source_mods_load_async_state_result.stage', 'source_mods_load_async_state_result.total_sprites', 'source_mods_load_async_state_result.filter', 'source_mods_load_async_state_result.entries', 'source_mods_load_async_state_result.shadow_results', 'source_mods_load_async_state_result.total_pages', 'source_mods_load_async_state_result.total_time_ms', 'source_mods_load_async_state_result.flush_get_pixmap']


class C08ModsLoadAsyncTests(unittest.TestCase):
    def test_c08_mods_load_async_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2854']['java_method'], 'Mods.loadAsync()')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2854']['source_symbols'])
        self.assertEqual(ledger['N2854']['godot_owner'], 'SourceModsState.source_mods_load_async_state')
        self.assertEqual(ledger['N2854']['runtime_proof'], '/root/C08ModsLoadAsyncProof')
        for name in ['test_c08_mods_load_async_registration', 'test_all_c08_mods_load_async_input_evidence_is_exact', 'test_mods_load_async_state', 'test_reference_graph_and_actual_c08_mods_load_async']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2854']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_async_state'))
        self.assertTrue(ledger['N2854']['deferred_exprs'])

    def test_all_c08_mods_load_async_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_async_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2854']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_load_async_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_import_mod_state('), state_text.index('static func source_mods_load_async_state('))
        self.assertLess(state_text.index('static func source_mods_load_async_state('), state_text.index('static func source_mods_wait_for_main_state('))
        self.assertIn('static func source_mods_load_async_state(mods: Array, tasks: Array, linear_setting: bool, page_type_textures: Dictionary, atlas_regions: Array, packed_names: Array, packed_regions: Dictionary, shadow_textures: Dictionary, shadow_has: Array, probe_names: Array, probe_regions: Array, content_map: Array, texture_resize: Dictionary, atlas_textures_size: int, time_since_ms: int, flush_pixmap_disposed: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_load_async(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsLoadAsyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LOAD_ASYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

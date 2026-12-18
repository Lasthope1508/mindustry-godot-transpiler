import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataManagerRegenerateContentSpritesProof.gd'

PROOF_KEYS = ['regen_empty_force', 'regen_filter_hash_remove', 'regen_saver_add', 'regen_saver_add_errors', 'regen_saver_has_get', 'regen_create_icons_throw_dispose', 'regen_reload_load_icons', 'regen_headless_no_load']

EXPECTED_EXPRS = ['    public void regenerateContentSprites(boolean forcePack){', '        var allContent = patcher.getAddedContent();', '        //TODO: what to do when headless (server?)', '        if(allContent.isEmpty()){', '            if(forcePack) reloadImages();', '            return;', '        Seq<UnlockableContent> contentToPack = allContent.select(c -> c instanceof UnlockableContent && c.minfo.asset != null).as();', '        ObjectSet<String> existingContentHashes = new ObjectSet<>();', '        ObjectSet<String> imagesWithHashes = new ObjectSet<>();', '        ObjectMap<UnlockableContent, String> hashes = new ObjectMap<>();', '        //store hashes based on JSON contents', '        for(var content : contentToPack){', '            String hash = content.minfo.asset.hashData();', '            hashes.put(content, hash);', '            existingContentHashes.add(hash);', '        var images = getImages();', '        images.removeAll(i -> {', '            if(i.isGenerated()){', '                Fi file = new Fi(i.path);', '                String imageToContentHash = file.parent().name();', '                imagesWithHashes.add(imageToContentHash);', "                //don't remove images that correspond to content that exists with that hash", '                return !existingContentHashes.contains(imageToContentHash);', '            return false;', '        });', "        //remove content that doesn't need to be packed", '        contentToPack.removeAll(u -> imagesWithHashes.contains(hashes.get(u)));', '        ObjectMap<String, ImageAsset> imageMap = new ObjectMap<>();', '        for(var image : images){', '            imageMap.put(DataImagePacker.regionPrefix + image.name, image);', '        int[] packed = {0};', '        ObjectMap<String, PixmapRegion> imagePixmaps = new ObjectMap<>();', '        PixmapRegion error = new PixmapRegion(Pixmaps.blankPixmap());', '        UnlockableContent[] currentContent = {null};', '        String[] currentHash = {null};', '        MultiPacker saver = new MultiPacker(false){', '            @Override', '            public void add(PageType type, String name, PixmapRegion region, int[] splits, int[] pads){', '                try{', '                    if(region.pixmap.width > 2000) throw new IllegalArgumentException("Max image size exceeded");', '                    //strip duplicate prefix', '                    if(name.startsWith(DataImagePacker.regionPrefix)) name = name.substring(DataImagePacker.regionPrefix.length());', '                    String path = "generated/" + currentHash[0] + "/" + name + ".png";', '                    ImageAsset newImage = new ImageAsset();', '                    newImage.setPath(path);', '                    //it would be nice to do this async, but the pixmap typically gets disposed right after add() exist', '                    byte[] bytes = PixmapIO.writePngBytes(region.pixmap);', '                    newImage.updateData(bytes);', '                    images.add(newImage);', '                    packed[0] ++;', '                    Log.err("Failed to pack image " + name, e);', '            public boolean has(String name){', '                return imageMap.containsKey(name);', '            public boolean has(PageType type, String name){', '                return has(name);', '            public @Nullable PixmapRegion get(TextureRegion region){', '                return get(((AtlasRegion)region).name);', '            public PixmapRegion get(String name){', '                var pix = imagePixmaps.get(name);', '                if(pix != null) return pix;', '                var image = imageMap.get(name);', '                if(image == null) return error;', '                    var result = new PixmapRegion(new Pixmap(image.getCacheFileNoNull()));', '                    imagePixmaps.put(name, result);', '                    return result;', '                    Log.err("Failed loading image: " + image.path, e);', '                    imagePixmaps.put(name, error);', '                    return error;', '            currentContent[0] = content;', '            currentHash[0] = hashes.get(content);', '            try{', '               content.createIcons(saver);', '                Log.err(e);', '        imagePixmaps.each((key, val) -> val.pixmap.dispose());', '        error.pixmap.dispose();', '        if(packed[0] > 0 || forcePack){', '            reloadImages();', '            if(!Vars.headless){', '                for(var cont : contentToPack){', '                    try{', '                        cont.loadIcon();', '                        cont.load();', '                        Log.err("Failed to load icons for " + cont, e);']

INPUT_SYMBOLS = ['source_data_manager_regenerate_content_sprites_state_input.force_pack', 'source_data_manager_regenerate_content_sprites_state_input.added_content', 'source_data_manager_regenerate_content_sprites_state_input.images', 'source_data_manager_regenerate_content_sprites_state_input.headless', 'source_data_manager_regenerate_content_sprites_state_result.ops', 'source_data_manager_regenerate_content_sprites_state_result.packed', 'source_data_manager_regenerate_content_sprites_state_result.images', 'source_data_manager_regenerate_content_sprites_state_result.content_to_pack', 'source_data_manager_regenerate_content_sprites_state_result.early_return']


class C08DataManagerRegenerateContentSpritesTests(unittest.TestCase):
    def test_c08_data_manager_regenerate_content_sprites_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2858']['java_method'], 'DataManager.regenerateContentSprites(boolean)')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2858']['source_symbols'])
        self.assertEqual(ledger['N2858']['godot_owner'], 'SourceDataManagerState.source_data_manager_regenerate_content_sprites_state')
        self.assertEqual(ledger['N2858']['runtime_proof'], '/root/C08DataManagerRegenerateContentSpritesProof')
        for name in ['test_c08_data_manager_regenerate_content_sprites_registration', 'test_all_c08_data_manager_regenerate_content_sprites_input_evidence_is_exact', 'test_data_manager_regenerate_content_sprites_state', 'test_reference_graph_and_actual_c08_data_manager_regenerate_content_sprites']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2858']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataManagerState.source_data_manager_regenerate_content_sprites_state'))
        self.assertTrue(ledger['N2858']['deferred_exprs'])

    def test_all_c08_data_manager_regenerate_content_sprites_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_regenerate_content_sprites_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataManager.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2858']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_manager_regenerate_content_sprites_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_manager_reload_content_state('), state_text.index('static func source_data_manager_regenerate_content_sprites_state('))
        self.assertLess(state_text.index('static func source_data_manager_regenerate_content_sprites_state('), state_text.index('static func source_data_manager_reload_patches_state('))
        self.assertIn('static func source_data_manager_regenerate_content_sprites_state(force_pack: bool, added_content: Array, images: Array, headless: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_manager_regenerate_content_sprites(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataManagerRegenerateContentSpritesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_MANAGER_REGENERATE_CONTENT_SPRITES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

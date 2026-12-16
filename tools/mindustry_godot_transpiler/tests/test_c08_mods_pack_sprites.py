import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsPackSpritesProof.gd'

PROOF_KEYS = ['pack_sprites_prefix_full_name', 'pack_sprites_category_prefix_not_doubled', 'pack_sprites_empty_base_skipped', 'pack_sprites_override_warn_atlas_miss', 'pack_sprites_prefix_skips_atlas_check', 'pack_sprites_bleed_and_resize', 'pack_sprites_read_throw_wrapped', 'pack_sprites_region_dot_split']

EXPECTED_EXPRS = ['    private void packSprites(MultiPacker packer, Seq<Fi> sprites, LoadedMod mod, boolean prefix, Seq<Future<Runnable>> tasks, ObjectFloatMap<String> textureResize){', '        boolean bleed = Core.settings.getBool("linear", true) && !mod.meta.pregenerated;', '        float textureScale = mod.meta.texturescale;', '        for(Fi file : sprites){', '            baseName = file.nameWithoutExtension(),', '            regionName = baseName.contains(".") ? baseName.substring(0, baseName.indexOf(".")) : baseName;', '            if(baseName.isEmpty()) continue; //fixes #11855 in case anyone tries to do it again', '            if(!prefix && !Core.atlas.has(regionName)){', '                Log.warn("Sprite \'@\' in mod \'@\' attempts to override a non-existent sprite.", regionName, mod.name);', '            tasks.add(mainExecutor.submit(() -> {', '                    Pixmap pix = new Pixmap(file.readBytes());', '                    if(bleed){', '                        Pixmaps.bleed(pix, 2);', '                    return () -> {', "                        int hyphen = baseName.indexOf('-');", '                        String fullName = ((prefix && !(hyphen != -1 && baseName.substring(hyphen + 1).startsWith(mod.name + "-"))) ? mod.name + "-" : "") + baseName;', '                        packer.add(getPage(file), fullName, new PixmapRegion(pix));', '                        if(textureScale != 1.0f){', '                            textureResize.put(fullName, textureScale);', '                        pix.dispose();', '                    throw new Exception("Failed to load image " + file + " for mod " + mod.name, e);']

INPUT_SYMBOLS = ['source_mods_pack_sprites_state_input.mod_name', 'source_mods_pack_sprites_state_input.prefix', 'source_mods_pack_sprites_state_input.linear_setting', 'source_mods_pack_sprites_state_input.pregenerated', 'source_mods_pack_sprites_state_input.texture_scale', 'source_mods_pack_sprites_state_input.sprites', 'source_mods_pack_sprites_state_result.ops', 'source_mods_pack_sprites_state_result.tasks', 'source_mods_pack_sprites_state_result.texture_resize', 'source_mods_pack_sprites_state_result.warnings', 'source_mods_pack_sprites_state_result.atlas_checked', 'source_mods_pack_sprites_state_result.bleed']


class C08ModsPackSpritesTests(unittest.TestCase):
    def test_c08_mods_pack_sprites_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.packSprites(MultiPacker, Seq<Fi>, LoadedMod, boolean, Seq<Future<Runnable>>, ObjectFloatMap<String>)', ledger['N2824']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2824']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_pack_sprites_state', ledger['N2824']['godot_owner'])
        self.assertIn('/root/C08ModsPackSpritesProof', ledger['N2824']['runtime_proof'])
        for name in ['test_c08_mods_pack_sprites_registration', 'test_all_c08_mods_pack_sprites_input_evidence_is_exact', 'test_mods_pack_sprites_state', 'test_reference_graph_and_actual_c08_mods_pack_sprites']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2824']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_pack_sprites_state'))
        self.assertTrue(ledger['N2824']['deferred_exprs'])

    def test_all_c08_mods_pack_sprites_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_pack_sprites_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2824']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_pack_sprites_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_load_icon_state('), state_text.index('static func source_mods_pack_sprites_state('))
        self.assertLess(state_text.index('static func source_mods_pack_sprites_state('), state_text.index('static func source_mods_load_sync_state('))
        self.assertIn('static func source_mods_pack_sprites_state(mod_name: String, prefix: bool, linear_setting: bool, pregenerated: bool, texture_scale: float, sprites: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_pack_sprites(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsPackSpritesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_PACK_SPRITES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

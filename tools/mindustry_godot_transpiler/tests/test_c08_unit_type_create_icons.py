import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeCreateIconsProof.gd'

PROOF_KEYS = ['unit_type_create_icons_no_constructor', 'unit_type_create_icons_atlas_outline', 'unit_type_create_icons_skip_existing', 'unit_type_create_icons_outline_seq', 'unit_type_create_icons_crawler_segments', 'unit_type_create_icons_weapon_filter', 'unit_type_create_icons_tread_frames', 'unit_type_create_icons_no_outlines']

EXPECTED_EXPRS = ['    public void createIcons(MultiPacker packer){', '        super.createIcons(packer);', '        if(constructor == null) throw new IllegalArgumentException("No constructor set up for unit \'" + name + "\', add this argument to your units field: `constructor = UnitEntity::create`");', '        sample = constructor.get();', '        var toOutline = new Seq<TextureRegion>();', '        getRegionsToOutline(toOutline);', '        for(var region : toOutline){', '            if(region instanceof AtlasRegion atlas && !Core.atlas.has(atlas.name + "-outline")){', '                String regionName = atlas.name;', '                Pixmap outlined = Pixmaps.outline(packer.get(region), outlineColor, outlineRadius);', '                Drawf.checkBleed(outlined);', '                packer.add(PageType.main, regionName + "-outline", outlined);', '                outlined.dispose();', '            }', '        }', '        if(outlines){', '            Seq<TextureRegion> outlineSeq = Seq.with(region, jointRegion, footRegion, baseJointRegion, legRegion, treadRegion);', '            if(Core.atlas.has(name + "-leg-base")){', '                outlineSeq.add(legBaseRegion);', '            }', '            //note that mods with these regions already outlined will have *two* outlines made, which is... undesirable', '            for(var outlineTarget : outlineSeq){', '                if(!outlineTarget.found()) continue;', '                makeOutline(PageType.main, packer, outlineTarget, alwaysCreateOutline && region == outlineTarget, outlineColor, outlineRadius);', '            }', '            if(sample instanceof Crawlc){', '                for(int i = 0; i < segments; i++){', '                    makeOutline(packer, segmentRegions[i], name + "-segment-outline" + i, outlineColor, outlineRadius);', '                }', '            }', '            for(Weapon weapon : weapons){', '                if(!weapon.name.isEmpty() && (minfo.mod == null || weapon.name.startsWith(minfo.mod.name)) && (weapon.top || !packer.isOutlined(weapon.name) || weapon.parts.contains(p -> p.under))){', '                    makeOutline(PageType.main, packer, weapon.region, !weapon.top || weapon.parts.contains(p -> p.under), outlineColor, outlineRadius);', '                }', '            }', '        }', '        if(sample instanceof Tankc){', '            PixmapRegion pix = packer.get(treadRegion);', '            for(int r = 0; r < treadRects.length; r++){', '                Rect treadRect = treadRects[r];', '                //slice is always 1 pixel wide', '                Pixmap slice = pix.crop((int)(treadRect.x + pix.width/2f), (int)(treadRect.y + pix.height/2f), 1, (int)treadRect.height);', '                int frames = treadFrames;', '                for(int i = 0; i < frames; i++){', '                    int pullOffset = treadPullOffset;', '                    Pixmap frame = new Pixmap(slice.width, slice.height);', '                    for(int y = 0; y < slice.height; y++){', '                        int idx = y + i;', '                        if(idx >= slice.height){', '                            idx -= slice.height;', '                            idx += pullOffset;', '                            idx = Mathf.mod(idx, slice.height);', '                        }', '                        frame.setRaw(0, y, slice.getRaw(0, idx));', '                    }', '                    packer.add(PageType.main, name + "-treads" + r + "-" + i, frame);', '                    frame.dispose();', '                }', '                slice.dispose();', '            }', '        }', '    }']

INPUT_SYMBOLS = ['source_unit_type_create_icons_state_input.type_desc', 'source_unit_type_create_icons_state_input.packer', 'source_unit_type_create_icons_state_input.sample', 'source_unit_type_create_icons_state_input.to_outline', 'source_unit_type_create_icons_state_input.outline_targets', 'source_unit_type_create_icons_state_input.leg_base_target', 'source_unit_type_create_icons_state_input.weapons', 'source_unit_type_create_icons_state_input.tread_pixels', 'source_unit_type_create_icons_state_result.ops', 'source_unit_type_create_icons_state_result.throws', 'source_unit_type_create_icons_state_result.message', 'source_unit_type_create_icons_state_result.sample', 'source_unit_type_create_icons_state_result.tread_frames']


class C08UnitTypeCreateIconsTests(unittest.TestCase):
    def test_c08_unit_type_create_icons_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.createIcons(MultiPacker)', ledger['N2800']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2800']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_create_icons_state', ledger['N2800']['godot_owner'])
        self.assertIn('/root/C08UnitTypeCreateIconsProof', ledger['N2800']['runtime_proof'])
        for name in ['test_c08_unit_type_create_icons_registration', 'test_all_c08_unit_type_create_icons_input_evidence_is_exact', 'test_unit_type_create_icons_state', 'test_reference_graph_and_actual_c08_unit_type_create_icons']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2800']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_create_icons_state'))
        self.assertTrue(ledger['N2800']['deferred_exprs'])

    def test_all_c08_unit_type_create_icons_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_create_icons_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2800']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_create_icons_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_create_icons_state(type_desc: Dictionary, packer: Variant, sample: Variant, to_outline: Array, outline_targets: Array, leg_base_target: Variant, weapons: Array, tread_pixels: Array) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_unit_type_weapons_dps_sum_state('),
            state.index('static func source_unit_type_create_icons_state('),
        )
        self.assertLess(
            state.index('static func source_unit_type_create_icons_state('),
            state.index('static func source_unit_type_post_init_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_create_icons(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeCreateIconsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_CREATE_ICONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

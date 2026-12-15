import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherCreatedProof.gd'

PROOF_KEYS = ['created_weapon_init_load', 'created_content_init_post_load', 'created_draw_part_parent_name', 'created_draw_block_parent_token', 'created_parent_skips_self', 'created_headless_no_load', 'created_other_no_ops', 'created_parent_last_match']

EXPECTED_EXPRS = ['public class DataPatcher{', '    void created(Object object){', '        if(object instanceof Weapon weapon){', '            weapon.init();', '        }else if(object instanceof Content cont){', '            cont.init();', '            cont.postInit();', '        }', '', '        if(!Vars.headless){', '            Object parent = null;', '            //find last item on the stack that can be mapped to this part or weapon', '            for(int i = visitStack.size - 1; i >= 0; i --){', '                Object o = visitStack.items[i];', '                if(o != object && (o instanceof Content || o instanceof Weapon)){', '                    parent = o;', '                    break;', '                }', '            }', '            if(object instanceof DrawPart part && parent instanceof MappableContent cont){', '                part.load(cont.name);', '            }else if(object instanceof DrawPart part && parent instanceof Weapon w){', '                part.load(w.name);', '            }else if(object instanceof DrawBlock draw && parent instanceof Block block){', '                draw.load(block);', '            }else if(object instanceof Weapon weapon){', '                weapon.load();', '            }else if(object instanceof Content cont){', '                cont.load();', '            }', '        }', '    }']

INPUT_SYMBOLS = ['source_data_patcher_created_state_input.object', 'source_data_patcher_created_state_input.headless', 'source_data_patcher_created_state_input.visit_stack', 'source_data_patcher_created_state_result.ops', 'source_data_patcher_created_state_result.parent', 'source_data_patcher_created_state_result.parent_search_evaluated']


class C08DataPatcherCreatedTests(unittest.TestCase):
    def test_c08_data_patcher_created_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.created(Object)', ledger['N2789']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2789']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_created_state', ledger['N2789']['godot_owner'])
        self.assertIn('/root/C08DataPatcherCreatedProof', ledger['N2789']['runtime_proof'])
        for name in ['test_c08_data_patcher_created_registration', 'test_all_c08_data_patcher_created_input_evidence_is_exact', 'test_data_patcher_created_state', 'test_reference_graph_and_actual_c08_data_patcher_created']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2789']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_created_state'))
        self.assertTrue(ledger['N2789']['deferred_exprs'])

    def test_all_c08_data_patcher_created_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_created_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2789']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_created_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_patcher_visit_state('), state_text.index('static func source_data_patcher_created_state('))
        self.assertLess(state_text.index('static func source_data_patcher_created_state('), state_text.index('static func source_data_patcher_resolve_state('))
        self.assertIn('static func source_data_patcher_created_state(object: Dictionary, headless: bool, visit_stack: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_created(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherCreatedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_CREATED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ItemLoadIconProof.gd'

PROOF_KEYS = ['item_load_icon_super_op', 'item_load_icon_plain_regions', 'item_load_icon_transition_regions', 'item_load_icon_copies', 'item_load_icon_frame_pick', 'item_load_icon_no_frames', 'item_load_icon_negative_length_throws', 'item_load_icon_result_shape']

EXPECTED_EXPRS = ['    public void loadIcon(){', '        super.loadIcon();', '        if(frames > 0){', '            TextureRegion[] regions = new TextureRegion[frames * (transitionFrames + 1)];', '            if(transitionFrames <= 0){', '                for(int i = 1; i <= frames; i++){', '                    regions[i - 1] = Core.atlas.find(name + i);', '            }else{', '                for(int i = 0; i < frames; i++){', '                    regions[i * (transitionFrames + 1)] = Core.atlas.find(name + (i + 1));', '                    for(int j = 1; j <= transitionFrames; j++){', '                        int index = i * (transitionFrames + 1) + j;', '                        regions[index] = Core.atlas.find(name + "-t" + index);', '            fullIcon = new TextureRegion(fullIcon);', '            uiIcon = new TextureRegion(uiIcon);', '            Events.run(Trigger.update, () -> {', '                int frame = (int)(Time.globalTime / frameTime) % regions.length;', '                fullIcon.set(regions[frame]);', '                uiIcon.set(regions[frame]);']

INPUT_SYMBOLS = ['source_item_load_icon_state_input.name', 'source_item_load_icon_state_input.frames', 'source_item_load_icon_state_input.transition_frames', 'source_item_load_icon_state_input.frame_time', 'source_item_load_icon_state_input.global_time', 'source_item_load_icon_state_result.ops', 'source_item_load_icon_state_result.regions', 'source_item_load_icon_state_result.regions_length', 'source_item_load_icon_state_result.frame', 'source_item_load_icon_state_result.throws']


class C08ItemLoadIconTests(unittest.TestCase):
    def test_c08_item_load_icon_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Item.loadIcon()', ledger['N2801']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2801']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_item_load_icon_state', ledger['N2801']['godot_owner'])
        self.assertIn('/root/C08ItemLoadIconProof', ledger['N2801']['runtime_proof'])
        for name in ['test_c08_item_load_icon_registration', 'test_all_c08_item_load_icon_input_evidence_is_exact', 'test_item_load_icon_state', 'test_reference_graph_and_actual_c08_item_load_icon']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2801']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_load_icon_state'))
        self.assertTrue(ledger['N2801']['deferred_exprs'])

    def test_all_c08_item_load_icon_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_item_load_icon_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Item.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2801']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_item_load_icon_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_item_load_icon_state(name: String, frames: int, transition_frames: int, frame_time: float, global_time: float) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_item_is_hidden_state('),
            state.index('static func source_item_load_icon_state('),
        )
        self.assertLess(
            state.index('static func source_item_load_icon_state('),
            state.index('static func source_item_create_icons_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_item_load_icon(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ItemLoadIconProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ITEM_LOAD_ICON_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

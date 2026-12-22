import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsRotatedProof.gd'

PROOF_KEYS = ['counter_basic', 'clockwise_basic', 'even_offset_multiblock', 'points_and_logic_links', 'tmp_target_and_swap', 'null_block_partial', 'null_input', 'rotation_and_short_wrap']

EXPECTED_EXPRS = ['    private static Schematic rotated(Schematic input, boolean counter){', '        int direction = Mathf.sign(counter);', '        Schematic schem = input == tmpSchem ? tmpSchem2 : tmpSchem;', '        Pools.freeAll(schem.tiles);', '        int ox = schem.width/2, oy = schem.height/2;', '            req.config = BuildPlan.pointConfig(req.block, req.config, p -> {', '                    cx = -cy;', '                    cx = cy;', '            float wx = (req.x - ox) * tilesize + req.block.offset, wy = (req.y - oy) * tilesize + req.block.offset;', '            req.x = (short)(World.toTile(wx - req.block.offset) + ox);', '            req.rotation = (byte)Mathf.mod(req.rotation + direction, 4);', '        schem.width = input.height;', '        return schem;']

INPUT_SYMBOLS = ['source_schematics_rotated_state_input.input_present', 'source_schematics_rotated_state_input.input_is_tmp', 'source_schematics_rotated_state_input.width', 'source_schematics_rotated_state_input.height', 'source_schematics_rotated_state_input.tiles', 'source_schematics_rotated_state_input.counter', 'source_schematics_rotated_state_result.target', 'source_schematics_rotated_state_result.direction', 'source_schematics_rotated_state_result.width', 'source_schematics_rotated_state_result.height', 'source_schematics_rotated_state_result.tiles', 'source_schematics_rotated_state_result.ops', 'source_schematics_rotated_state_result.error']


class C08SchematicsRotatedTests(unittest.TestCase):
    def test_c08_schematics_rotated_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.rotated(Schematic,boolean)', ledger['N2883']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2883']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_rotated_state', ledger['N2883']['godot_owner'])
        self.assertIn('/root/C08SchematicsRotatedProof', ledger['N2883']['runtime_proof'])
        for name in ['test_c08_schematics_rotated_registration', 'test_all_c08_schematics_rotated_input_evidence_is_exact', 'test_schematics_rotated_state', 'test_reference_graph_and_actual_c08_schematics_rotated']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2883']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_rotated_state'))
        self.assertTrue(ledger['N2883']['deferred_exprs'])
        self.assertTrue(any('F6' in d and 'pointConfig' in d for d in ledger['N2883']['deferred_exprs']))

    def test_all_c08_schematics_rotated_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_rotated_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2883']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_rotated_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_rotated_state(', state)
        self.assertLess(state.index('static func source_schematics_rotate_state('), state.index('static func source_schematics_rotated_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_rotated(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsRotatedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_ROTATED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

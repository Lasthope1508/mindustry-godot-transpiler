import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsCheckLoadoutProof.gd'

PROOF_KEYS = ['no_core_unchanged', 'custom_oversize_rejected', 'custom_sandbox_rejected', 'custom_locked_rejected', 'custom_multi_core_rejected', 'custom_valid_cached_not_default', 'non_custom_becomes_default', 'input_not_mutated']

EXPECTED_EXPRS = ['    private void checkLoadout(Schematic s, boolean customSchem){', '        Stile core = s.tiles.find(t -> t.block instanceof CoreBlock);', '        if(core == null) return;', '        int cores = s.tiles.count(t -> t.block instanceof CoreBlock);', '        int maxSize = getMaxLaunchSize(core.block);', '        if((customSchem && (s.width > maxSize || s.height > maxSize', '            || s.tiles.contains(t -> t.block.buildVisibility == BuildVisibility.sandboxOnly || !t.block.unlocked()) || cores > 1))) return;', '        loadouts.get((CoreBlock)core.block, Seq::new).add(s);', '        if(!customSchem){', '            defaultLoadouts.put((CoreBlock)core.block, s);']

INPUT_SYMBOLS = ['source_schematics_check_loadout_input.loadouts', 'source_schematics_check_loadout_input.default_loadouts', 'source_schematics_check_loadout_input.schematic', 'source_schematics_check_loadout_input.custom_schem', 'source_schematics_check_loadout_input.pad', 'source_schematics_check_loadout_result.loadouts', 'source_schematics_check_loadout_result.default_loadouts']


class C08SchematicsCheckLoadoutTests(unittest.TestCase):
    def test_c08_schematics_check_loadout_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.checkLoadout(Schematic, boolean)', ledger['N2720']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2720']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_check_loadout_state', ledger['N2720']['godot_owner'])
        self.assertIn('/root/C08SchematicsCheckLoadoutProof', ledger['N2720']['runtime_proof'])
        for name in ['test_c08_schematics_check_loadout_registration', 'test_all_c08_schematics_check_loadout_input_evidence_is_exact', 'test_schematics_check_loadout_state', 'test_reference_graph_and_actual_c08_schematics_check_loadout']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2720']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_check_loadout_state'))
        self.assertTrue(ledger['N2720']['deferred_exprs'])

    def test_all_c08_schematics_check_loadout_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_check_loadout_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2720']['exact_exprs'], expr)

    def test_schematics_check_loadout_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_schematics_is_default_loadout_state('), state_text.index('static func source_schematics_check_loadout_state('))
        self.assertLess(state_text.index('static func source_schematics_check_loadout_state('), state_text.index('static func source_schematics_get_max_launch_size_state('))
        self.assertIn('static func source_schematics_check_loadout_state(loadouts: Dictionary, default_loadouts: Dictionary, schematic: Dictionary, custom_schem: bool, pad: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_check_loadout(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsCheckLoadoutProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_CHECK_LOADOUT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

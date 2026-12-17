import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWaveSpawnRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SpawnGroupCreateUnitWaveProof.gd'

PROOF_KEYS = ['spawn_group_create_unit_wave_delegate_zeros', 'spawn_group_create_unit_wave_empty_cons', 'spawn_group_create_unit_wave_identity', 'spawn_group_create_unit_wave_team_wave', 'spawn_group_create_unit_wave_single_op', 'spawn_group_create_unit_wave_group_identity', 'spawn_group_create_unit_wave_null_result', 'spawn_group_create_unit_wave_keys']

EXPECTED_EXPRS = ['    public Unit createUnit(Team team, int wave){', '        return createUnit(team, 0f, 0f, 0f, wave, u -> {});', '    }']

INPUT_SYMBOLS = ['source_spawn_group_create_unit_wave_state_input.group', 'source_spawn_group_create_unit_wave_state_input.team', 'source_spawn_group_create_unit_wave_state_input.wave', 'source_spawn_group_create_unit_wave_state_input.delegate_result', 'source_spawn_group_create_unit_wave_state_result.unit', 'source_spawn_group_create_unit_wave_state_result.ops']


class C08SpawnGroupCreateUnitWaveTests(unittest.TestCase):
    def test_c08_spawn_group_create_unit_wave_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SpawnGroup.createUnit(Team, int)', ledger['N2826']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2826']['source_symbols'])
        self.assertIn('SourceWaveSpawnRuntimeState.source_spawn_group_create_unit_wave_state', ledger['N2826']['godot_owner'])
        self.assertIn('/root/C08SpawnGroupCreateUnitWaveProof', ledger['N2826']['runtime_proof'])
        for name in ['test_c08_spawn_group_create_unit_wave_registration', 'test_all_c08_spawn_group_create_unit_wave_input_evidence_is_exact', 'test_spawn_group_create_unit_wave_state', 'test_reference_graph_and_actual_c08_spawn_group_create_unit_wave']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2826']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_create_unit_wave_state'))
        self.assertTrue(ledger['N2826']['deferred_exprs'])

    def test_all_c08_spawn_group_create_unit_wave_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_create_unit_wave_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SpawnGroup.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2826']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_spawn_group_create_unit_wave_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_spawn_group_create_unit_wave_state(group: Dictionary, team: Variant, wave: int, delegate_result: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_spawn_group_create_unit_state("),
            state.index("static func source_spawn_group_create_unit_wave_state("),
        )
        self.assertLess(
            state.index("static func source_spawn_group_create_unit_wave_state("),
            state.index("static func source_spawn_group_write_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_spawn_group_create_unit_wave(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SpawnGroupCreateUnitWaveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SPAWN_GROUP_CREATE_UNIT_WAVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

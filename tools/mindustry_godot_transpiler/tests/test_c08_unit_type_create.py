import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeCreateProof.gd'

PROOF_KEYS = ['unit_type_create_team_and_type', 'unit_type_create_command_assigned', 'unit_type_create_command_skipped', 'unit_type_create_abilities_order', 'unit_type_create_elevation_flying', 'unit_type_create_elevation_ground_heal', 'unit_type_create_timed_kill_lifetime', 'unit_type_create_unit_identity']

EXPECTED_EXPRS = ['    public Unit create(Team team){', '        Unit unit = constructor.get();', '        unit.team = team;', '        unit.setType(this);', '        if(unit.controller() instanceof CommandAI command && defaultCommand != null){', '            command.command = defaultCommand;', '        }', '        for(var ability : unit.abilities){', '            ability.created(unit);', '        }', '        unit.elevation = flying ? 1f : 0;', '        unit.heal();', '        if(unit instanceof TimedKillc u){', '            u.lifetime(lifetime);', '        }', '        return unit;', '    }']

INPUT_SYMBOLS = ['source_unit_type_create_state_input.type_desc', 'source_unit_type_create_state_input.team', 'source_unit_type_create_state_input.unit', 'source_unit_type_create_state_result.unit', 'source_unit_type_create_state_result.ops', 'source_unit_type_create_state_result.elevation', 'source_unit_type_create_state_result.command_assigned']


class C08UnitTypeCreateTests(unittest.TestCase):
    def test_c08_unit_type_create_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.create(Team)', ledger['N2783']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2783']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_create_state', ledger['N2783']['godot_owner'])
        self.assertIn('/root/C08UnitTypeCreateProof', ledger['N2783']['runtime_proof'])
        for name in ['test_c08_unit_type_create_registration', 'test_all_c08_unit_type_create_input_evidence_is_exact', 'test_unit_type_create_state', 'test_reference_graph_and_actual_c08_unit_type_create']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2783']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_create_state'))
        self.assertTrue(ledger['N2783']['deferred_exprs'])

    def test_all_c08_unit_type_create_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_create_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2783']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_create_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_create_state(type_desc: Dictionary, team: Variant, unit: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index('static func create_controller_state('),
            state.index('static func source_unit_type_create_state('),
        )
        self.assertLess(
            state.index('static func source_unit_type_create_state('),
            state.index('static func source_unit_type_spawn_rotation_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_create(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeCreateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_CREATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

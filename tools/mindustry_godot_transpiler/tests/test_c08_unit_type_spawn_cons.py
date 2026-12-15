import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeSpawnConsProof.gd'

PROOF_KEYS = ['unit_type_spawn_cons_single', 'unit_type_spawn_cons_chain', 'unit_type_spawn_cons_no_cons', 'unit_type_spawn_cons_sample_not_segmentc', 'unit_type_spawn_cons_out_not_segmentc', 'unit_type_spawn_cons_end_unit', 'unit_type_spawn_cons_rotation_90', 'unit_type_spawn_cons_segment_unit_fallback']

EXPECTED_EXPRS = ['    public Unit spawn(Team team, float x, float y, float rotation, @Nullable Cons<Unit> cons){', '        float offsetX = 0f, offsetY = 0f;', '        if(segmentUnits > 1 && sample instanceof Segmentc){', '            Tmp.v1.trns(rotation, segmentSpacing * segmentUnits / 2f);', '            offsetX = Tmp.v1.x;', '            offsetY = Tmp.v1.y;', '        }', '        Unit out = create(team);', '        out.rotation = rotation;', '        out.set(x + offsetX, y + offsetY);', '        out.add();', '        if(cons != null) cons.get(out);', '        if(segmentUnits > 1 && out instanceof Segmentc){', '            Unit last = out;', '            UnitType segType = segmentUnit == null ? this : segmentUnit;', '            for(int i = 0; i < segmentUnits; i++){', '                UnitType type = i == segmentUnits - 1 && segmentEndUnit != null ? segmentEndUnit : segType;', '                Unit next = type.create(team);', '                Tmp.v1.trns(rotation, segmentSpacing * (i + 1));', '                next.set(x - Tmp.v1.x + offsetX, y - Tmp.v1.y + offsetY);', '                next.rotation = rotation;', '                next.add();', '                ((Segmentc)last).addChild(next);', '                if(cons != null) cons.get(next);', '                last = next;', '            }', '        }', '        return out;', '    }']

INPUT_SYMBOLS = ['source_unit_type_spawn_cons_state_input.type_desc', 'source_unit_type_spawn_cons_state_input.team', 'source_unit_type_spawn_cons_state_input.x', 'source_unit_type_spawn_cons_state_input.y', 'source_unit_type_spawn_cons_state_input.rotation', 'source_unit_type_spawn_cons_state_input.cons', 'source_unit_type_spawn_cons_state_input.sample_is_segmentc', 'source_unit_type_spawn_cons_state_input.out_is_segmentc', 'source_unit_type_spawn_cons_state_input.units', 'source_unit_type_spawn_cons_state_result.unit', 'source_unit_type_spawn_cons_state_result.units', 'source_unit_type_spawn_cons_state_result.ops', 'source_unit_type_spawn_cons_state_result.offset_x', 'source_unit_type_spawn_cons_state_result.offset_y']


class C08UnitTypeSpawnConsTests(unittest.TestCase):
    def test_c08_unit_type_spawn_cons_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.spawn(Team, float, float, float, Cons<Unit>)', ledger['N2800']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2800']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_spawn_cons_state', ledger['N2800']['godot_owner'])
        self.assertIn('/root/C08UnitTypeSpawnConsProof', ledger['N2800']['runtime_proof'])
        for name in ['test_c08_unit_type_spawn_cons_registration', 'test_all_c08_unit_type_spawn_cons_input_evidence_is_exact', 'test_unit_type_spawn_cons_state', 'test_reference_graph_and_actual_c08_unit_type_spawn_cons']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2800']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_spawn_cons_state'))
        self.assertTrue(ledger['N2800']['deferred_exprs'])

    def test_all_c08_unit_type_spawn_cons_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_spawn_cons_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2800']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_spawn_cons_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_spawn_cons_state(type_desc: Dictionary, team: Variant, x: float, y: float, rotation: float, cons: Variant, sample_is_segmentc: bool, out_is_segmentc: bool, units: Array) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_unit_type_create_state('),
            state.index('static func source_unit_type_spawn_cons_state('),
        )
        self.assertLess(
            state.index('static func source_unit_type_spawn_cons_state('),
            state.index('static func source_unit_type_spawn_rotation_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_spawn_cons(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeSpawnConsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_SPAWN_CONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

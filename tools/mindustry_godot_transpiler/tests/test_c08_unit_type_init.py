import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeInitProof.gd'

PROOF_KEYS = ['ground_defaults', 'water_preset', 'flying_space_and_layer', 'mirror_weapons', 'no_attack_weapon_mine_range', 'preset_values_kept', 'boost_flying_duplicate_commands', 'big_hit_sounds_and_capacity']

EXPECTED_EXPRS = ['        Unit example = constructor.get();', '        allowLegStep = example instanceof Legsc || example instanceof Crawlc;', '            immunities.add(StatusEffects.wet);', '        if(deathSound == Sounds.unset){', '            lightRadius = Math.max(60f, hitSize * 2.3f);', '        clipSize = Math.max(clipSize, lightRadius * 1.1f);', '            itemCapacity = Math.max(Mathf.round((int)(hitSize * 4f), 10), 10);', '            fogRadius = Math.max(58f * 3f, hitSize * 2f) / 8f;', '            stepShake = Mathf.round((hitSize - 11f) / 9f);', '        weapons.each(Weapon::init);', '        estimateDps();']

INPUT_SYMBOLS = ['source_unit_type_init_state_input.type_desc', 'source_unit_type_init_state_input.weapons', 'source_unit_type_init_state_input.abilities', 'source_unit_type_init_state_input.commands', 'source_unit_type_init_state_input.stances', 'source_unit_type_init_state_input.engines', 'source_unit_type_init_state_result.ops', 'source_unit_type_init_state_result.allow_leg_step', 'source_unit_type_init_state_result.naval', 'source_unit_type_init_state_result.can_drown', 'source_unit_type_init_state_result.emit_walk_sound', 'source_unit_type_init_state_result.omni_movement', 'source_unit_type_init_state_result.immunities_added', 'source_unit_type_init_state_result.shadow_elevation', 'source_unit_type_init_state_result.env_enabled', 'source_unit_type_init_state_result.death_sound', 'source_unit_type_init_state_result.wreck_sound', 'source_unit_type_init_state_result.light_radius', 'source_unit_type_init_state_result.auto_find_target', 'source_unit_type_init_state_result.flying_layer', 'source_unit_type_init_state_result.clip_size', 'source_unit_type_init_state_result.single_target', 'source_unit_type_init_state_result.item_capacity', 'source_unit_type_init_state_result.range', 'source_unit_type_init_state_result.max_range', 'source_unit_type_init_state_result.fog_radius', 'source_unit_type_init_state_result.mech_stride', 'source_unit_type_init_state_result.segment_spacing', 'source_unit_type_init_state_result.aim_dst', 'source_unit_type_init_state_result.step_shake', 'source_unit_type_init_state_result.mech_step_particles', 'source_unit_type_init_state_result.engines', 'source_unit_type_init_state_result.tread_effect', 'source_unit_type_init_state_result.mine_beam_offset', 'source_unit_type_init_state_result.weapons', 'source_unit_type_init_state_result.can_heal', 'source_unit_type_init_state_result.can_attack', 'source_unit_type_init_state_result.commands', 'source_unit_type_init_state_result.default_command', 'source_unit_type_init_state_result.stances']


class C08UnitTypeInitTests(unittest.TestCase):
    def test_c08_unit_type_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.init()', ledger['N2881']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2881']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_init_state', ledger['N2881']['godot_owner'])
        self.assertIn('/root/C08UnitTypeInitProof', ledger['N2881']['runtime_proof'])
        for name in ['test_c08_unit_type_init_registration', 'test_all_c08_unit_type_init_input_evidence_is_exact', 'test_unit_type_init_state', 'test_reference_graph_and_actual_c08_unit_type_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2881']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_init_state'))
        self.assertTrue(ledger['N2881']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2800' in d for d in ledger['N2881']['deferred_exprs']))

    def test_all_c08_unit_type_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2881']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_init_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_init_state(', state)
        self.assertLess(state.index('static func source_unit_type_init_path_type_state('), state.index('static func source_unit_type_init_state('))
        self.assertLess(state.index('static func source_unit_type_init_state('), state.index('static func source_unit_type_research_requirements_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

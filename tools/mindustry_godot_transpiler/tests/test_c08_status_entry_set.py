import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
OWNER = 'SourceStatusEntryState.source_status_entry_set_state'
FRAME_KEYS = {'effect', 'time', 'damageTime', 'damageMultiplier', 'healthMultiplier', 'speedMultiplier', 'reloadMultiplier', 'buildSpeedMultiplier', 'dragMultiplier', 'armorOverride'}
PROOF_KEYS = [
    'returns_same_receiver_identity', 'alias_observes_two_assignments',
    'effect_reference_identity', 'effect_not_mutated_by_set',
    'effect_later_mutation_visible', 'preserves_damage_time',
    'preserves_six_nondefault_multipliers', 'preserves_nondefault_armor',
    'preserves_extension_identity', 'negative_time_unchanged',
    'zero_time_unchanged', 'fractional_time_unchanged',
    'null_effect_assignment', 'repeated_calls_reuse_receiver',
    'old_effect_unchanged', 'no_receiver_fields_added_or_removed',
]


def read(name, key):
    return json.loads((GENERATED / name).read_text(encoding='utf-8'))[key]


class C08StatusEntrySetTests(unittest.TestCase):
    def test_c08_status_entry_set_registration(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3002' in ledger, 'N3002 StatusEntry setter has not been registered')
        entry = ledger['N3002']
        self.assertEqual(entry['java_source'], 'core/src/mindustry/entities/units/StatusEntry.java')
        self.assertEqual(entry['java_method'], 'StatusEntry.set(StatusEffect effect, float time)')
        self.assertEqual(entry['godot_owner'], OWNER)
        self.assertEqual(entry['runtime_proof'], '/root/C08StatusEntrySetProof')
        symbols = read('source_symbol_registry.json', 'symbols')
        self.assertEqual({symbols[name]['godot_owner'] for name in entry['source_symbols']}, {OWNER})
        self.assertTrue(entry['deferred_exprs'])
        self.assertTrue((ROOT / 'godot-mindustry/src/game/SourceStatusEntryState.gd').is_file())

    def test_all_c08_status_entry_set_evidence_is_exact(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3002' in ledger, 'N3002 source evidence is absent')
        entry = ledger['N3002']
        source = (ROOT / 'mindustry-upstream' / entry['java_source']).read_text(encoding='utf-8')
        for expr in entry['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, source)
        symbols = read('source_symbol_registry.json', 'symbols')
        for name in entry['source_symbols']:
            with self.subTest(symbol=name):
                self.assertIn(symbols[name]['java_expr'], source)

    def test_status_entry_set_full_receiver_and_return_this_contract(self):
        contracts = read('source_api_contracts.json', 'contracts')
        schemas = read('source_state_schema.json', 'schemas')
        self.assertTrue(OWNER in contracts, 'StatusEntry setter contract is absent')
        contract = contracts[OWNER]
        self.assertEqual([p['name'] for p in contract['params']], ['frame', 'effect', 'time'])
        self.assertEqual(contract['return_keys'], ['entry'])
        inputs = schemas['source_status_entry_set_state_input']['keys']
        outputs = schemas['source_status_entry_set_state_result']['keys']
        self.assertEqual(inputs['frame']['schema'], 'source_status_entry_frame')
        self.assertEqual(outputs['entry']['schema'], 'source_status_entry_frame')
        self.assertEqual(outputs['entry']['java_expr'], 'return this;')
        self.assertIn('same', outputs['entry']['rule'])
        self.assertEqual(inputs['effect']['type'], 'Variant')
        self.assertEqual(inputs['time']['type'], 'float')
        fields = schemas['source_status_entry_frame']['keys']
        self.assertEqual(set(fields), FRAME_KEYS)
        self.assertEqual(fields['effect']['type'], 'Variant')
        self.assertTrue(all(fields[k]['type'] == 'float' for k in FRAME_KEYS - {'effect'}))
        self.assertIn('ten-field', inputs['frame']['rule'])
        self.assertIn('extension', inputs['frame']['rule'])
        proof = (ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEntrySetProof.gd').read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(proof_key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_entry_set(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot executable required')
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEntrySetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_ENTRY_SET_PROOF ')]
        self.assertEqual(len(payloads), 1, output)
        self.assertTrue(payloads[0]['matches'], payloads[0])
        for key in PROOF_KEYS:
            with self.subTest(proof_key=key):
                self.assertTrue(payloads[0][key], payloads[0])


if __name__ == '__main__':
    unittest.main()

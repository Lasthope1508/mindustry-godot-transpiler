import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadSeqReadProof.gd'

PROOF_KEYS = ['payload_seq_read_old_format', 'payload_seq_read_new_format', 'payload_seq_read_zero_old', 'payload_seq_read_null_skipped', 'payload_seq_read_duplicate_merges', 'payload_seq_read_total_wrap', 'payload_seq_read_short_eof', 'payload_seq_read_min_short_count']

EXPECTED_EXPRS = ['    public void read(Reads read){', '        total = 0;', '        payloads.clear();', '        short amount = read.s();', '        if(amount >= 0){', '            //old format, block only - can safely ignore, really', '            for(int i = 0; i < amount; i++){', '                add(Vars.content.block(read.s()), read.i());', '            }', '        }else{', '            //new format', '            for(int i = 0; i < -amount; i++){', '                add(Vars.content.getByID(ContentType.all[read.ub()], read.s()), read.i());', '            }', '        }', '    }']

INPUT_SYMBOLS = ['source_payload_seq_read_state_input.amount', 'source_payload_seq_read_state_input.records', 'source_payload_seq_read_state_result.ops', 'source_payload_seq_read_state_result.entries', 'source_payload_seq_read_state_result.total', 'source_payload_seq_read_state_result.format', 'source_payload_seq_read_state_result.throws', 'source_payload_seq_read_state_result.expected']


class C08PayloadSeqReadTests(unittest.TestCase):
    def test_c08_payload_seq_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PayloadSeq.read(Reads)', ledger['N2799']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2799']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_payload_seq_read_state', ledger['N2799']['godot_owner'])
        self.assertIn('/root/C08PayloadSeqReadProof', ledger['N2799']['runtime_proof'])
        for name in ['test_c08_payload_seq_read_registration', 'test_all_c08_payload_seq_read_input_evidence_is_exact', 'test_payload_seq_read_state', 'test_reference_graph_and_actual_c08_payload_seq_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2799']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_read_state'))
        self.assertTrue(ledger['N2799']['deferred_exprs'])

    def test_all_c08_payload_seq_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2799']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_seq_read_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_payload_seq_read_state(amount: int, records: Array) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_payload_seq_write_state('),
            state.index('static func source_payload_seq_read_state('),
        )
        self.assertLess(
            state.index('static func source_payload_seq_read_state('),
            state.index('static func source_item_seq_check_negative_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_seq_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadSeqReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_SEQ_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

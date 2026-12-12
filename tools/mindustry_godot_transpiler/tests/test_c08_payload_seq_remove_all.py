import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PayloadSeqRemoveAllProof.gd'

PROOF_KEYS = ['payload_seq_remove_all_survivors', 'payload_seq_remove_all_total', 'payload_seq_remove_all_removed_order', 'payload_seq_remove_all_none', 'payload_seq_remove_all_every', 'payload_seq_remove_all_empty', 'payload_seq_remove_all_negative_total', 'payload_seq_remove_all_input_untouched']

EXPECTED_EXPRS = ['    public PayloadSeq removeAll(Boolf<UnlockableContent> pred){', '        Entries<UnlockableContent> iter = payloads.iterator();', '        while(iter.hasNext()){', '            Entry<UnlockableContent> e = iter.next();', '            if(pred.get(e.key)){', '                iter.remove();', '                total -= e.value;', '        return this;']

INPUT_SYMBOLS = ['source_payload_seq_remove_all_input.entries', 'source_payload_seq_remove_all_input.total', 'source_payload_seq_remove_all_input.pred_results', 'source_payload_seq_remove_all_result.entries', 'source_payload_seq_remove_all_result.total', 'source_payload_seq_remove_all_result.removed']


class C08PayloadSeqRemoveAllTests(unittest.TestCase):
    def test_c08_payload_seq_remove_all_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PayloadSeq.removeAll(Boolf<UnlockableContent>)', ledger['N2724']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2724']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_payload_seq_remove_all_state', ledger['N2724']['godot_owner'])
        self.assertIn('/root/C08PayloadSeqRemoveAllProof', ledger['N2724']['runtime_proof'])
        for name in ['test_c08_payload_seq_remove_all_registration', 'test_all_c08_payload_seq_remove_all_input_evidence_is_exact', 'test_payload_seq_remove_all_state', 'test_reference_graph_and_actual_c08_payload_seq_remove_all']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2724']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_remove_all_state'))
        self.assertTrue(ledger['N2724']['deferred_exprs'])

    def test_all_c08_payload_seq_remove_all_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_payload_seq_remove_all_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/PayloadSeq.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2724']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_payload_seq_remove_all_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_payload_seq_any_state('), state_text.index('static func source_payload_seq_remove_all_state('))
        self.assertLess(state_text.index('static func source_payload_seq_remove_all_state('), state_text.index('static func source_payload_seq_get_state('))
        self.assertIn('static func source_payload_seq_remove_all_state(entries: Array, total: int, pred_results: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_payload_seq_remove_all(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PayloadSeqRemoveAllProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PAYLOAD_SEQ_REMOVE_ALL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

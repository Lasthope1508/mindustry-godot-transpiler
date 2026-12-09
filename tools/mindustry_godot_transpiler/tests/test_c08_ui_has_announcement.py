import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCEUISTATE_STATE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
C08UIHASANNOUNCEMENTPROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIHasAnnouncementProof.gd'

PROOF_KEYS = [
    "has_announcement_both_true",
    "has_announcement_no_announcement",
    "has_announcement_no_parent",
    "has_announcement_neither",
    "has_announcement_result_is_bool",
    "has_announcement_returns_one_key_envelope",
    "has_announcement_result_has_has_announcement_key",
    "has_announcement_deterministic",
]

EXPECTED_EXPRS = [
    "    public boolean hasAnnouncement(){",
    "        return lastAnnouncement != null && lastAnnouncement.parent != null;",
    "public class UI implements ApplicationListener, Loadable{",
]

INPUT_SYMBOLS = [
    "source_ui_has_announcement_state_input.announcement_present",
    "source_ui_has_announcement_state_input.has_parent",
    "source_ui_has_announcement_state_result.has_announcement",
]


class C08UIHasAnnouncementTests(unittest.TestCase):
    def test_c08_ui_has_announcement_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UI.hasAnnouncement() is one of the thirteen bundled methods of
        # N2628 (batch C8-30, C8-28 SLOT-A10, Tier A).
        self.assertIn(
            'UI.hasAnnouncement()',
            ledger['N2628']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2628']['source_symbols'])
        self.assertIn(
            'SourceUIState.source_ui_has_announcement_state',
            ledger['N2628']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UIHasAnnouncementProof',
            ledger['N2628']['runtime_proof'],
        )
        for name in [
            'test_c08_ui_has_announcement_registration',
            'test_all_c08_ui_has_announcement_input_evidence_is_exact',
            'test_ui_has_announcement_state',
            'test_reference_graph_and_actual_c08_ui_has_announcement',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2628']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_has_announcement_state'))
        self.assertTrue(ledger['N2628']['deferred_exprs'])

    def test_all_c08_ui_has_announcement_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_has_announcement_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2628']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_has_announcement_state(self):
        state = SOURCEUISTATE_STATE.read_text(encoding='utf-8')
        #     public boolean hasAnnouncement(){
        #         return lastAnnouncement != null && lastAnnouncement.parent != null;
        #     }
        self.assertIn('static func source_ui_has_announcement_state(announcement_present: bool, has_parent: bool) -> Dictionary:', state)
        self.assertIn('return {"has_announcement": announcement_present and has_parent}', state)
        self.assertLess(
            state.index('static func source_ui_get_icon_string_state('),
            state.index('static func source_ui_has_announcement_state('),
        )
        proof = C08UIHASANNOUNCEMENTPROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_has_announcement(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIHasAnnouncementProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_HAS_ANNOUNCEMENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

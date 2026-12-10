import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorIconCharProof.gd'

PROOF_KEYS = ['icon_char_content_emoji', 'icon_char_icon_fallback', 'icon_char_null', 'icon_char_content_wins_over_icon', 'icon_char_is_string_or_null', 'icon_char_returns_one_key_envelope', 'icon_char_deterministic', 'icon_char_stateless_across_calls']

EXPECTED_EXPRS = ['    public String iconChar(){', '        if(info.contentIcon != null) return info.contentIcon.emoji();', '        if(info.icon != null) return (char)Iconc.codes.get(info.icon) + "";', '        return null;', 'public class Sector{']


class C08SectorIconCharTests(unittest.TestCase):
    def test_c08_sector_icon_char_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Sector.iconChar() (Sector.java:175-178) is
        # one of the six bundled planet/sector compute
        # methods of N2657 (batch C8-36 SLOT-B6, Tier B,
        # MIRROR). Frame: the content-icon emoji is
        # precomputed as content_emoji (nullable), the
        # Iconc code char as icon_char, gated by
        # icon_present; GD only picks between them in
        # Java order, never the live SectorInfo.
        self.assertIn(
            'Sector.iconChar()',
            ledger['N2657']['java_method'],
        )
        for symbol_name in ['source_sector_icon_char_state_input.content_emoji', 'source_sector_icon_char_state_input.icon_present', 'source_sector_icon_char_state_input.icon_char', 'source_sector_icon_char_state_result.icon_char']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2657']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_icon_char_state',
            ledger['N2657']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorIconCharProof',
            ledger['N2657']['runtime_proof'],
        )
        for name in ['test_c08_sector_icon_char_registration', 'test_all_c08_sector_icon_char_input_evidence_is_exact', 'test_sector_icon_char_state', 'test_reference_graph_and_actual_c08_sector_icon_char']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2657']['tests'])
        for symbol_name in ['source_sector_icon_char_state_input.content_emoji', 'source_sector_icon_char_state_input.icon_present', 'source_sector_icon_char_state_input.icon_char', 'source_sector_icon_char_state_result.icon_char']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_icon_char_state'))
        self.assertTrue(ledger['N2657']['deferred_exprs'])

    def test_all_c08_sector_icon_char_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_sector_icon_char_state_input.content_emoji', 'source_sector_icon_char_state_input.icon_present', 'source_sector_icon_char_state_input.icon_char', 'source_sector_icon_char_state_result.icon_char']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_icon_char_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2657']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_icon_char_state(self):
        content_registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # Sector.iconChar() (Sector.java:175-178):
        # content emoji first, then the Iconc code
        # char, else null. Nullable return lives in
        # the Dictionary envelope (the N2653
        # validator rule). Second Sector function
        # after name (Java 153) and before hasSave
        # (Java 186) in Java order.
        for line in ['static func source_sector_icon_char_state(content_emoji, icon_present: bool, icon_char: String) -> Dictionary:', 'return {"icon_char": content_emoji}', 'return {"icon_char": null}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: iconChar sits after name and
        # before hasSave.
        self.assertLess(
            content_registry_state.index('static func source_sector_name_state('),
            content_registry_state.index('static func source_sector_icon_char_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_sector_icon_char_state('),
            content_registry_state.index('static func source_sector_has_save_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_icon_char(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorIconCharProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_ICON_CHAR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

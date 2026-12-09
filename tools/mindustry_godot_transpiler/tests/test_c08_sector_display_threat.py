import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorDisplayThreatProof.gd'

PROOF_KEYS = ['display_threat_red_hex', 'display_threat_green_hex', 'display_threat_black_hex', 'display_threat_includes_text', 'display_threat_is_string', 'display_threat_returns_one_key_envelope', 'display_threat_deterministic', 'display_threat_stateless_across_calls']

EXPECTED_EXPRS = ['    public String displayThreat(){', '        float step = 0.25f;', '        String color = Tmp.c1.set(Color.white).lerp(Color.scarlet, Mathf.round(threat, step)).toString();', '        String[] threats = {"low", "medium", "high", "extreme", "eradication"};', '        int index = Math.min((int)(threat / step), threats.length - 1);', '        return "[#" + color + "]" + Core.bundle.get("threat." + threats[index]);', 'public class Sector{']


class C08SectorDisplayThreatTests(unittest.TestCase):
    def test_c08_sector_display_threat_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Sector.displayThreat() (Sector.java:79-84) is
        # one of the six bundled maps/type compute
        # methods of N2656 (batch C8-36 SLOT-B5, Tier B,
        # MIRROR). Frame: the white-to-scarlet lerp is
        # precomputed as lerped_color (arc Color.lerp
        # clamps; the lerp factor is arc
        # Mathf.round(threat, 0.25), which truncates --
        # Mathf.java:508-510) and the bundle lookup is
        # precomputed as threat_text; GD only formats
        # "[#" + color + "]" + text.
        self.assertIn(
            'Sector.displayThreat()',
            ledger['N2656']['java_method'],
        )
        for symbol_name in ['source_sector_display_threat_state_input.lerped_color', 'source_sector_display_threat_state_input.threat_text', 'source_sector_display_threat_state_result.display_threat']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2656']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_display_threat_state',
            ledger['N2656']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorDisplayThreatProof',
            ledger['N2656']['runtime_proof'],
        )
        for name in ['test_c08_sector_display_threat_registration', 'test_all_c08_sector_display_threat_input_evidence_is_exact', 'test_sector_display_threat_state', 'test_reference_graph_and_actual_c08_sector_display_threat']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2656']['tests'])
        for symbol_name in ['source_sector_display_threat_state_input.lerped_color', 'source_sector_display_threat_state_input.threat_text', 'source_sector_display_threat_state_result.display_threat']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_display_threat_state'))
        self.assertTrue(ledger['N2656']['deferred_exprs'])

    def test_all_c08_sector_display_threat_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_sector_display_threat_state_input.lerped_color', 'source_sector_display_threat_state_input.threat_text', 'source_sector_display_threat_state_result.display_threat']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_display_threat_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2656']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_display_threat_state(self):
        content_registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # Sector.displayThreat() (Sector.java:79-84):
        # "[#" + color + "]" + threat text. The color
        # is the arc Color.toString() hex -- 8 hex
        # digits RRGGBBAA, zero-padded (arc
        # Color.java:775-778) -- which GD matches with
        # Color.to_html(true). Sixth of the six N2656
        # bundled methods (Java 79), the first Sector
        # function in this file, before
        # allowLaunchSchematics (Java 93) in Java order.
        for line in ['static func source_sector_display_threat_state(lerped_color: Color, threat_text: String) -> Dictionary:', 'return {"display_threat": "[#" + lerped_color.to_html(true) + "]" + threat_text}']:
            with self.subTest(line=line):
                self.assertIn(line, content_registry_state)
        # Placement: displayThreat sits after the Planet
        # family (after source_planet_visible_state) and
        # before allowLaunchSchematics.
        self.assertLess(
            content_registry_state.index('static func source_planet_visible_state('),
            content_registry_state.index('static func source_sector_display_threat_state('),
        )
        self.assertLess(
            content_registry_state.index('static func source_sector_display_threat_state('),
            content_registry_state.index('static func source_sector_allow_launch_schematics_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_display_threat(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorDisplayThreatProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_DISPLAY_THREAT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()

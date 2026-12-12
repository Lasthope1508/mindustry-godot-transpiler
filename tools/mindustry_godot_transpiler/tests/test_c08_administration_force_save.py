import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / "godot-mindustry/src/game/SourceAdministrationState.gd"
PROOF = ROOT / "godot-mindustry/tools/runtime_proofs/C08AdministrationForceSaveProof.gd"
EXPRS = [
    "    public void forceSave(){",
    "        if(modified && loaded){",
    '            Core.settings.putJson("player-data", playerInfo);',
    '            Core.settings.putJson("ip-kicks", kickedIPs);',
    '            Core.settings.putJson("ip-bans", String.class, bannedIPs);',
    '            Core.settings.putJson("whitelist-ids", String.class, whitelist);',
    '            Core.settings.putJson("banned-subnets", String.class, subnetBans);',
    '            Core.settings.putJson("banned-names", String.class, bannedNames.map(Pattern::pattern));',
    "            modified = false;",
]
SYMBOLS = [
    "source_administration_force_save_input.state",
    "source_administration_force_save_result.state",
    "source_administration_force_save_result.modified",
    "source_administration_force_save_result.persisted",
]


class C08AdministrationForceSaveTests(unittest.TestCase):
    def test_registration(self):
        ledger = json.loads((ROOT / "godot-mindustry/src/generated/source_slice_ledger.json").read_text())["slices"]
        symbols = json.loads((ROOT / "godot-mindustry/src/generated/source_symbol_registry.json").read_text())["symbols"]
        self.assertIn("Administration.forceSave()", ledger["N3023"]["java_method"])
        self.assertIn("SourceAdministrationState.source_administration_force_save_state", ledger["N3023"]["godot_owner"])
        for name in SYMBOLS:
            self.assertIn(name, ledger["N3023"]["source_symbols"])
            self.assertTrue(symbols[name]["godot_owner"].startswith("SourceAdministrationState.source_administration_force_save_state"))

    def test_exact_source_and_state_contract(self):
        upstream = (ROOT / "mindustry-upstream/core/src/mindustry/net/Administration.java").read_text()
        ledger = json.loads((ROOT / "godot-mindustry/src/generated/source_slice_ledger.json").read_text())["slices"]["N3023"]
        for expr in EXPRS:
            self.assertIn(expr, upstream)
            self.assertIn(expr, ledger["exact_exprs"])
        text = STATE.read_text()
        self.assertIn("static func source_administration_force_save_state(state: Dictionary) -> Dictionary:", text)
        proof = PROOF.read_text()
        for key in ["guard_requires_modified_and_loaded", "persisted_resets_modified", "unloaded_preserves_modified", "state_identity"]:
            self.assertIn(key, proof)

    def test_reference_graph_and_actual(self):
        godot = shutil.which("Godot_v4.6.2-stable_win64_console.exe") or shutil.which("godot")
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, "--headless", "--path", str(ROOT / "godot-mindustry"), "--scene", "tools/runtime_proofs/C08AdministrationForceSaveProof.tscn", "--quit-after", "300"], capture_output=True, text=True, timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn("ERROR:", output)
        proof = [json.loads(line.split(" ", 1)[1]) for line in output.splitlines() if line.startswith("C_08_ADMINISTRATION_FORCE_SAVE_PROOF ")]
        self.assertEqual(len(proof), 1, output)
        self.assertTrue(proof[0]["matches"], proof[0])


if __name__ == "__main__":
    unittest.main()

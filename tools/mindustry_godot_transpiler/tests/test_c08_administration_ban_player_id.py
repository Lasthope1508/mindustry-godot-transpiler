import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / "godot-mindustry/src/game/SourceAdministrationState.gd"
PROOF = ROOT / "godot-mindustry/tools/runtime_proofs/C08AdministrationBanPlayerIdProof.gd"
EXPRS = [
    "    public boolean banPlayerID(String id){",
    "        if(playerInfo.containsKey(id) && playerInfo.get(id).banned)",
    "            return false;",
    "        getCreateInfo(id).banned = true;",
    "        save();",
    "        Events.fire(new PlayerBanEvent(Groups.player.find(p -> id.equals(p.uuid())), id));",
    "        return true;",
]
SYMBOLS = [
    "source_administration_ban_player_id_input.id",
    "source_administration_ban_player_id_input.state",
    "source_administration_ban_player_id_result.state",
    "source_administration_ban_player_id_result.modified",
    "source_administration_ban_player_id_result.banned",
    "source_administration_ban_player_id_result.event_fired",
]


class C08AdministrationBanPlayerIdTests(unittest.TestCase):
    def test_registration(self):
        ledger = json.loads((ROOT / "godot-mindustry/src/generated/source_slice_ledger.json").read_text())["slices"]
        symbols = json.loads((ROOT / "godot-mindustry/src/generated/source_symbol_registry.json").read_text())["symbols"]
        self.assertIn("Administration.banPlayerID(String)", ledger["N3025"]["java_method"])
        self.assertIn("SourceAdministrationState.source_administration_ban_player_id_state", ledger["N3025"]["godot_owner"])
        for name in SYMBOLS:
            self.assertIn(name, ledger["N3025"]["source_symbols"])
            self.assertTrue(symbols[name]["godot_owner"].startswith("SourceAdministrationState.source_administration_ban_player_id_state"))

    def test_exact_source_and_state_contract(self):
        upstream = (ROOT / "mindustry-upstream/core/src/mindustry/net/Administration.java").read_text()
        ledger = json.loads((ROOT / "godot-mindustry/src/generated/source_slice_ledger.json").read_text())["slices"]["N3025"]
        for expr in EXPRS:
            self.assertIn(expr, upstream)
            self.assertIn(expr, ledger["exact_exprs"])
        text = STATE.read_text()
        self.assertIn("static func source_administration_ban_player_id_state(id: String, state: Dictionary) -> Dictionary:", text)
        proof = PROOF.read_text()
        for key in ["duplicate_returns_false", "new_id_banned", "new_id_saved", "event_fired", "state_identity"]:
            self.assertIn(key, proof)

    def test_reference_graph_and_actual(self):
        godot = shutil.which("Godot_v4.6.2-stable_win64_console.exe") or shutil.which("godot")
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, "--headless", "--path", str(ROOT / "godot-mindustry"), "--scene", "tools/runtime_proofs/C08AdministrationBanPlayerIdProof.tscn", "--quit-after", "300"], capture_output=True, text=True, timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn("ERROR:", output)
        proof = [json.loads(line.split(" ", 1)[1]) for line in output.splitlines() if line.startswith("C_08_ADMINISTRATION_BAN_PLAYER_ID_PROOF ")]
        self.assertEqual(len(proof), 1, output)
        self.assertTrue(proof[0]["matches"], proof[0])


if __name__ == "__main__":
    unittest.main()

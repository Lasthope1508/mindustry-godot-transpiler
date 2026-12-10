"""N3018: actual LVar.set receiver body with explicit completion transport."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import socket
import subprocess
import tempfile
import unittest

from mindustry_port.emitter import emit_gdscript_classes
from lvar_value_compatibility_fixture import without_lvar_value_abi

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / "godot-mindustry"
GENERATED = PROJECT / "src/generated"
JAVA = ROOT / "mindustry-upstream/core/src/mindustry/logic/LVar.java"
RELATIVE = Path("mindustry/logic/LVar.gd")
PREVIOUS = "3e7b124763cbf541ac85a71f58be354a4d871bb5b04132c045eaba0fcc6ae3a3"


class C08LVarSetTests(unittest.TestCase):
    def test_slice_is_registered_without_closing_unproved_gameplay(self):
        ledger = json.loads((GENERATED / "source_slice_ledger.json").read_text())["slices"]
        self.assertTrue("N3018" in ledger, "missing LVar.set registration")
        self.assertEqual(ledger["N3018"]["java_method"], "LVar.set(LVar other)")

    def test_all_previous_receiver_bytes_preserved_except_selected_set_stub(self):
        source = (GENERATED / "classes" / RELATIVE).read_text(encoding="utf8")
        self.assertIn("require_receiver(other)", source)
        source = without_lvar_value_abi(self, source)
        normalized, count = re.subn(
            r"(?ms)^func java_method_set_14\([^\n]*\n.*?(?=^(?:static )?func |\Z)",
            "func java_method_set_14(_args: Array = []) -> Variant:\n\treturn null\n\n",
            source, count=1)
        self.assertEqual(count, 1)
        self.assertEqual(hashlib.sha256(normalized.encode()).hexdigest(), PREVIOUS)

    def test_regeneration_and_source_guard(self):
        original = JAVA.read_text(encoding="utf8")
        for old, new in [(None, None), ("isobj = other.isobj;", "isobj = false;"),
                         ("objval = other.objval;", "objval = null;"),
                         ("invalid(other.numval) ? 0 : other.numval", "other.numval")]:
            with self.subTest(mutation=new), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                path = root / "source" / "mindustry/logic/LVar.java"
                path.parent.mkdir(parents=True)
                path.write_text(original if old is None else original.replace(old, new, 1), encoding="utf8")
                if old is not None:
                    with self.assertRaisesRegex(ValueError, "LVar receiver route"):
                        emit_gdscript_classes(root / "source", root / "classes")
                else:
                    result = emit_gdscript_classes(root / "source", root / "classes")
                    self.assertEqual(result["failures"], [])
                    self.assertEqual(result["files"], [RELATIVE.as_posix()])
                    self.assertEqual((root / "classes" / RELATIVE).read_text(encoding="utf8"),
                                     (GENERATED / "classes" / RELATIVE).read_text(encoding="utf8"))

    def test_native_state_aliasing_and_abrupt_completion(self):
        proof = PROJECT / "tools/runtime_proofs/C08LVarSetProof.gd"
        self.assertTrue(proof.exists(), "actual LVar.set proof missing")
        engine = os.environ.get("GODOT_BIN") or shutil.which("godot")
        self.assertTrue(engine, "GODOT_BIN or godot required")
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(("127.0.0.1", 7777)), 0, "TCP 7777 busy")
        files = ["src/generated/classes/mindustry/logic/LVar.gd", "src/runtime/JavaCompletion.gd",
                 "src/runtime/JavaReferenceOperations.gd", "src/runtime/JavaExceptionIdentity.gd",
                 "src/runtime/java_lang/Throwable.gd", "src/runtime/java_lang/Exception.gd",
                 "src/runtime/java_lang/RuntimeException.gd", "src/runtime/java_lang/NullPointerException.gd",
                 "tools/runtime_proofs/C08LVarSetProof.gd", "tools/runtime_proofs/C08LVarSetProof.tscn",
                 "tools/runtime_proofs/C08LVarSetDerivedFixture.gd"]
        with tempfile.TemporaryDirectory(prefix="lvar-set-proof-") as temporary:
            project = Path(temporary)
            for relative in files:
                target = project / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(PROJECT / relative, target)
            (project / "project.godot").write_text('config_version=5\n', encoding="utf8")
            try:
                result = subprocess.run([engine, "--headless", "--path", str(project), "--quit-after", "120",
                    "--scene", "tools/runtime_proofs/C08LVarSetProof.tscn", "--", "--proof-cli"],
                    capture_output=True, text=True, encoding="utf8", timeout=30)
            except subprocess.TimeoutExpired as error:
                self.fail(f"timeout stdout={error.stdout!r} stderr={error.stderr!r}")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("ERROR:", result.stdout + result.stderr)
        payloads = [json.loads(line.split(" ", 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith("C08_LVAR_SET ")]
        self.assertEqual(len(payloads), 1, result.stdout + result.stderr)
        payload = payloads[0]
        self.assertEqual(payload["cases"], 280)
        self.assertEqual(payload["version"], "4.6.2.stable.official.71f334935")
        expected = set("normal_void object_identity_preserve_num object_null object_false_like numeric_preserve_obj invalid_positive_zero signed_zero finite_binary64 constant_ignored source_fields_preserved dest_unrelated_preserved self_object_alias self_numeric_alias no_virtual_setters lexical_invalid no_virtual_getters null_throws_npe null_preserves_all_fields two_callers_stop same_throwable_through_callers interleaved_transitions".split())
        self.assertEqual(set(payload["matches"]), expected)
        self.assertTrue(all(value is True for value in payload["matches"].values()), payload)


if __name__ == "__main__":
    unittest.main()

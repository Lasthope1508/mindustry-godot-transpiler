"""Checked null-reference foundation; not a completed gameplay method."""
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
FILES = [
    "src/runtime/JavaCompletion.gd",
    "src/runtime/JavaReferenceOperations.gd",
    "src/runtime/JavaExceptionIdentity.gd",
    "src/runtime/java_lang/Throwable.gd",
    "src/runtime/java_lang/Exception.gd",
    "src/runtime/java_lang/RuntimeException.gd",
    "src/runtime/java_lang/NullPointerException.gd",
    "tools/runtime_proofs/JavaNullReferenceCompletionProof.gd",
]


class JavaNullReferenceCompletionTests(unittest.TestCase):
    def test_null_dereference_type_identity_mutation_order_and_caller_noncontinuation(self):
        self.assertTrue((ROOT / "godot-mindustry" / FILES[1]).is_file(),
                        "checked Java reference operation missing")
        engine = os.environ.get("GODOT_BIN") or shutil.which("godot")
        self.assertTrue(engine, "GODOT_BIN or godot required; native proof cannot skip")
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(("127.0.0.1", 7777)), 0,
                                "runtime TCP 7777 busy; defer launch")
        with tempfile.TemporaryDirectory(prefix="java-null-proof-") as temporary:
            project = Path(temporary)
            for relative in FILES:
                destination = project / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / "godot-mindustry" / relative, destination)
            (project / "project.godot").write_text('config_version=5\n', encoding="utf8")
            try:
                result = subprocess.run(
                    [engine, "--headless", "--path", str(project), "--quit-after", "120",
                     "--script", FILES[-1]], capture_output=True, text=True, encoding="utf8", timeout=30)
            except subprocess.TimeoutExpired as error:
                self.fail(f"Native timeout; stdout={error.stdout!r}; stderr={error.stderr!r}")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("ERROR:", result.stdout + result.stderr)
        payloads = [json.loads(line.split(" ", 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith("JAVA_NULL_REFERENCE ")]
        self.assertEqual(len(payloads), 1, result.stdout + result.stderr)
        payload = payloads[0]
        self.assertEqual(payload["version"], "4.6.2.stable.official.71f334935")
        self.assertEqual(set(payload["matches"]), {
            "nonnull_same_receiver", "null_throws", "npe_identity", "runtime_exception_identity",
            "exception_identity", "throwable_identity", "object_identity", "unrelated_rejected",
            "fake_class_name_rejected", "null_not_throwable", "fresh_throwables",
            "same_throwable_across_callers", "source_order_preserved", "nonnull_callers_continue",
        })
        self.assertTrue(all(value is True for value in payload["matches"].values()), payload)


if __name__ == "__main__":
    unittest.main()

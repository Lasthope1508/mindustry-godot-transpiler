"""Behavioral foundation, zero source-method credits; selected graph is a fixture.

This does not certify emitter lowering, Throwable ancestry, or catch/finally.
"""
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / "godot-mindustry"
RUNTIME = PROJECT / "src/runtime/JavaCompletion.gd"
PROOF = PROJECT / "tools/runtime_proofs/JavaCompletionTransportProof.gd"


class JavaCompletionTransportTests(unittest.TestCase):
    def test_explicit_completion_preserves_identity_and_selected_caller_control_flow(self):
        self.assertTrue(RUNTIME.is_file(), "completion transport is not implemented")
        self.assertTrue(PROOF.is_file(), "selected caller graph proof is missing")
        engine = os.environ.get("GODOT_BIN") or shutil.which("godot")
        self.assertTrue(engine, "GODOT_BIN or godot required: native proof must not skip")
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(("127.0.0.1", 7777)), 0,
                                "another runtime owns TCP 7777; defer engine launch")
        with tempfile.TemporaryDirectory(prefix="java-completion-proof-") as temporary:
            path = Path(temporary)
            (path / "src/runtime").mkdir(parents=True)
            (path / "tools/runtime_proofs").mkdir(parents=True)
            shutil.copyfile(RUNTIME, path / "src/runtime/JavaCompletion.gd")
            shutil.copyfile(PROOF, path / "tools/runtime_proofs/JavaCompletionTransportProof.gd")
            (path / "project.godot").write_text(
                'config_version=5\n[application]\nconfig/name="Completion transport test"\n'
                '[rendering]\nrenderer/rendering_method="gl_compatibility"\n', encoding="utf8")
            try:
                result = subprocess.run(
                    [engine, "--headless", "--path", str(path), "--quit-after", "120", "--script",
                     "tools/runtime_proofs/JavaCompletionTransportProof.gd"],
                    capture_output=True, text=True, encoding="utf8", timeout=30)
            except subprocess.TimeoutExpired as error:
                self.fail(f"Native proof timed out; stdout={error.stdout!r}; stderr={error.stderr!r}")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("ERROR:", result.stdout + result.stderr)
        payloads = [json.loads(line.split(" ", 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith("JAVA_COMPLETION_TRANSPORT ")]
        self.assertEqual(len(payloads), 1, result.stdout + result.stderr)
        payload = payloads[0]
        self.assertEqual(payload["version"], "4.6.2.stable.official.71f334935")
        expected = {
            "normal_value", "normal_null_distinct_from_void", "void_normal",
            "throw_same_object", "throw_same_completion", "partial_mutations",
            "leaf_stops", "middle_stops", "outer_stops", "normal_all_callers_continue",
            "normal_callback_order", "callback_throw_stops_incrementer",
            "incrementer_throw_preserves_handler", "reentrant_no_context_bleed",
            "independent_throwables", "normal_false_zero_not_throw",
        }
        self.assertEqual(set(payload["matches"]), expected)
        self.assertTrue(all(value is True for value in payload["matches"].values()), payload)


if __name__ == "__main__":
    unittest.main()

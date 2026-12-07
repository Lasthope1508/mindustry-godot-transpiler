"""N3017: source-backed numeric receiver verification and preservation."""
import json
import shutil
import socket
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SLICE_ID = "N3017"
METHOD = 'numfOrNan'
BINDING = 'java_method_numfOrNan_8'
SCENE = 'C08LVarNumfOrNanProof'
OWNER = "LVar." + BINDING
SYMBOL = "source_l_var_" + METHOD + ".generated_receiver"
FLAGS = set('receiver_constructor_present seven_source_fields java_method_source_zeroargs return_abi binding_array_default instance_method_abi actual_float_type numeric_reads_preserve_all_seven original_invalid_preserves_all_seven object_reads_preserve_all_seven object_null_reads_preserve_all_seven direct_ignores_num_override direct_ignores_num_or_nan_override direct_no_virtual_sideeffects direct_derived_preserves_all_seven lexical_invalid_hidden_inf lexical_invalid_hidden_nan lexical_invalid_hidden_neg_inf lexical_invalid_hidden_preserves fresh_receivers_independent interleaved_current_field_reads constant_does_not_change_getter name_id_sync_time_preserved registry_valid one_headquarter_per_ssot numeric_positive_zero numeric_positive_zero_mirror numeric_negative_zero numeric_negative_zero_mirror numeric_even_midpoint_1 numeric_even_midpoint_1_mirror numeric_above_midpoint_1 numeric_above_midpoint_1_mirror numeric_even_midpoint_2 numeric_even_midpoint_2_mirror numeric_integer_low numeric_integer_low_mirror numeric_integer_high numeric_integer_high_mirror numeric_decimal numeric_decimal_mirror numeric_minimum_normal numeric_minimum_normal_mirror numeric_maximum_subnormal numeric_maximum_subnormal_mirror numeric_minimum_subnormal numeric_minimum_subnormal_mirror numeric_underflow_midpoint numeric_underflow_midpoint_mirror numeric_negative_underflow_midpoint numeric_negative_underflow_midpoint_mirror numeric_above_underflow_midpoint numeric_above_underflow_midpoint_mirror numeric_subnormal_even_midpoint numeric_subnormal_even_midpoint_mirror numeric_finite_maximum numeric_finite_maximum_mirror numeric_below_overflow numeric_below_overflow_mirror numeric_overflow_midpoint numeric_overflow_midpoint_mirror numeric_above_overflow numeric_above_overflow_mirror numeric_finite_huge numeric_finite_huge_mirror numeric_maximum_double numeric_maximum_double_mirror original_invalid_nan original_invalid_positive_inf original_invalid_negative_inf nonnull_object_0 nonnull_object_1 nonnull_object_2 nonnull_object_3 nonnull_object_4 nonnull_object_5 nonnull_object_6 nonnull_object_7 null_object_stale_0 null_object_stale_1 null_object_stale_2 null_object_stale_3 matches'.split())

class C08LVarNumfOrNanTests(unittest.TestCase):
    def test_missing_slice_registration_then_selected_source_binding(self):
        generated = ROOT / "godot-mindustry/src/generated"
        ledger = json.loads((generated / "source_slice_ledger.json").read_text(encoding="utf8"))["slices"]
        # First RED must be the newly allocated absent ledger key, before any
        # engine invocation. Replace only the allocation token after FREE check.
        entry = ledger[SLICE_ID]
        self.assertEqual(entry["source_method_credit"], 3)
        self.assertEqual(entry["prerequisite_method_credit"], 0)
        self.assertIn(OWNER, entry["generated_owners"])
        registry = json.loads((generated / "source_symbol_registry.json").read_text(encoding="utf8"))["symbols"]
        record = registry[SYMBOL]
        self.assertEqual(record["source_slice"], SLICE_ID)
        self.assertEqual(record["source_method_credit"], 1)
        self.assertEqual(record["java_method"], "LVar." + METHOD + "()")
        self.assertEqual(record["godot_owner"], OWNER)
        self.assertEqual(record["generated_owner"], OWNER)
        self.assertEqual(record["generated_return_type"], 'float')
        self.assertEqual(record["source_params"], [])
        self.assertFalse(record["generated_static"])
        self.assertEqual(record["runtime_proof"], "/root/" + SCENE)

    def test_reference_graph_and_actual_generated_numeric_receiver(self):
        engine = shutil.which("Godot_v4.6.2-stable_win64_console.exe") or shutil.which("godot")
        self.assertIsNotNone(engine)
        with socket.socket() as port:
            port.bind(("127.0.0.1", 7777))
        run = subprocess.run([engine, "--headless", "--path", str(ROOT / "godot-mindustry"),
                              "--scene", "tools/runtime_proofs/" + SCENE + ".tscn", "--quit-after", "300"],
                             capture_output=True, text=True, encoding="utf8", errors="replace", timeout=180)
        output = run.stdout + run.stderr
        self.assertEqual(run.returncode, 0, output)
        self.assertNotIn("ERROR:", output)
        # Prefix follows RuntimeProofState.proof_label, independently checked
        # below from its exact source convention before draft promotion.
        prefix = 'C_08L_VAR_NUMF_OR_NAN_PROOF '
        payloads = [json.loads(line.split(" ", 1)[1]) for line in output.splitlines() if line.startswith(prefix)]
        self.assertEqual(len(payloads), 1, output)
        self.assertEqual(set(payloads[0]), FLAGS)
        self.assertTrue(all(value is True for value in payloads[0].values()), payloads[0])

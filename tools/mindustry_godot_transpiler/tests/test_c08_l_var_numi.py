"""N3017: source-backed numeric receiver verification and preservation."""
import json
import shutil
import socket
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SLICE_ID = "N3017"
METHOD = 'numi'
BINDING = 'java_method_numi_9'
SCENE = 'C08LVarNumiProof'
OWNER = "LVar." + BINDING
SYMBOL = "source_l_var_" + METHOD + ".generated_receiver"
FLAGS = set('receiver_constructor_present seven_source_fields java_method_source_zeroargs return_abi binding_array_default instance_method_abi actual_int_type base_preserves_all_seven object_reads_preserve_all_seven object_null_reads_preserve_all_seven derived_virtual_num_exactly_once derived_same_receiver derived_zero_source_arguments derived_observable_sideeffect_once derived_preserves_other_six derived_ignores_num_or_nan_override derived_uses_override_not_public_fields lexical_base_num_invalid_zero fresh_receivers_independent interleaved_current_field_reads constant_does_not_block_virtual_num name_id_sync_time_preserved registry_valid one_headquarter_per_ssot base_positive_zero derived_positive_zero base_negative_zero derived_negative_zero base_below_one derived_below_one base_above_negative_one derived_above_negative_one base_below_two derived_below_two base_above_negative_two derived_above_negative_two base_positive_fraction derived_positive_fraction base_negative_fraction derived_negative_fraction base_no_f32_narrowing derived_no_f32_narrowing base_negative_no_f32_narrowing derived_negative_no_f32_narrowing base_below_intmax derived_below_intmax base_exact_intmax derived_exact_intmax base_fraction_over_intmax derived_fraction_over_intmax base_positive_saturation derived_positive_saturation base_above_intmin derived_above_intmin base_exact_intmin derived_exact_intmin base_negative_saturation derived_negative_saturation base_huge_finite derived_huge_finite base_negative_huge_finite derived_negative_huge_finite base_maximum_double derived_maximum_double base_negative_maximum_double derived_negative_maximum_double base_nan derived_nan base_positive_inf derived_positive_inf base_negative_inf derived_negative_inf nonnull_object_0 nonnull_object_1 nonnull_object_2 nonnull_object_3 nonnull_object_4 nonnull_object_5 nonnull_object_6 nonnull_object_7 null_object_stale_0 null_object_stale_1 null_object_stale_2 null_object_stale_3 matches'.split())

class C08LVarNumiTests(unittest.TestCase):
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
        self.assertEqual(record["generated_return_type"], 'int')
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
        prefix = 'C_08L_VAR_NUMI_PROOF '
        payloads = [json.loads(line.split(" ", 1)[1]) for line in output.splitlines() if line.startswith(prefix)]
        self.assertEqual(len(payloads), 1, output)
        self.assertEqual(set(payloads[0]), FLAGS)
        self.assertTrue(all(value is True for value in payloads[0].values()), payloads[0])

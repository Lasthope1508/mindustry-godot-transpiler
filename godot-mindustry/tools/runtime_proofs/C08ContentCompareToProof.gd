extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Content.compareTo(Content) (N2603):
	# Content.compareTo(Content) (Content.java:69-71):
	#     public int compareTo(Content c){
	#         return Integer.compare(id, c.id);
	#     }
	# The sign of the id ordering, exactly -1, 0 or
	# 1. The id is a Java short (Content.java:14)
	# promoted to int by Integer.compare -- the
	# proof drives the function with synthetic
	# frames (no live game state) and pins every
	# case. GD int is 64-bit and never wraps.

	# A greater id returns exactly 1.
	proof["compare_to_greater_id_returns_one"] = registry_state.source_content_compare_to_state(5, 3).get("compare_to") == 1

	# A smaller id returns exactly -1.
	proof["compare_to_smaller_id_returns_minus_one"] = registry_state.source_content_compare_to_state(3, 5).get("compare_to") == -1

	# Equal ids return exactly 0.
	proof["compare_to_equal_ids_return_zero"] = registry_state.source_content_compare_to_state(7, 7).get("compare_to") == 0

	# The result is a real int (Dictionary equality
	# is type-strict, so check the type).
	proof["compare_to_result_is_int"] = typeof(registry_state.source_content_compare_to_state(5, 3).get("compare_to")) == TYPE_INT

	# Negative ids follow the same numeric order.
	proof["compare_to_negative_ids_follow_order"] = registry_state.source_content_compare_to_state(-5, -2).get("compare_to") == -1 and registry_state.source_content_compare_to_state(-2, -5).get("compare_to") == 1

	# Zero orders below a positive id and above a
	# negative one.
	proof["compare_to_zero_against_positive_and_negative"] = registry_state.source_content_compare_to_state(0, 4).get("compare_to") == -1 and registry_state.source_content_compare_to_state(0, -4).get("compare_to") == 1

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_content_compare_to_state(5, 3)
	proof["compare_to_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("compare_to")

	# Repeated calls with the same input agree.
	proof["compare_to_stateless_across_calls"] = registry_state.source_content_compare_to_state(5, 3) == one_key_result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentCompareToProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

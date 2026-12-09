extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.copy() (N2623):
	# ItemSeq.copy() (ItemSeq.java:30-35):
	#     public ItemSeq copy(){
	#         ItemSeq out = new ItemSeq();
	#         out.total = total;
	#         System.arraycopy(values, 0, out.values, 0, values.length);
	#         return out;
	#     }
	# TRAP (duplicate, not alias): Array.duplicate() copies the slots,
	# so mutating the copy's values never touches the source.

	# The copy carries the same amounts and the same total.
	var values: Array = [0, 5, 0, 3]
	var result: Dictionary = registry_state.source_item_seq_copy_state(values, 8)
	var copied: Dictionary = result.get("copy")
	proof["copy_values_match_source"] = copied.get("values") == values
	proof["copy_total_matches_source"] = copied.get("total") == 8

	# Mutating a fresh copy leaves the source array untouched.
	var mutated: Dictionary = registry_state.source_item_seq_copy_state(values, 8).get("copy")
	mutated["values"][0] = 99
	proof["copy_is_independent_after_mutation"] = values == [0, 5, 0, 3] and mutated["values"][0] == 99

	# The result carries exactly the one envelope key.
	proof["copy_returns_one_key_envelope"] = result.size() == 1 and result.has("copy")

	# The copied values are a real Array.
	proof["copy_values_is_array"] = typeof(copied.get("values")) == TYPE_ARRAY

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_item_seq_copy_state(values, 8)
	proof["copy_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_item_seq_copy_state(values, 8)
	proof["copy_stateless_across_calls"] = third == result

	# The result carries the copy key.
	proof["copy_result_has_copy_key"] = result.has("copy")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

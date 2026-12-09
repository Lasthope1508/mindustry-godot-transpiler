extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.has(ItemSeq) (N2623):
	# ItemSeq.has(ItemSeq) (ItemSeq.java:83-90):
	#     public boolean has(ItemSeq seq){
	#         for(int i = 0; i < values.length; i++){
	#             if(seq.values[i] > values[i]){
	#                 return false;
	#             }
	#         }
	#         return true;
	#     }
	# TRAP (>, not >=): holding exactly the requested amount passes --
	# the proof pins the exact-amount boundary.

	# Every requested amount is covered by the held amount.
	var values: Array = [0, 5, 0, 3]
	proof["has_seq_true_when_all_covered"] = registry_state.source_item_seq_has_seq_state(values, [0, 2, 0, 3]).get("has") == true

	# One requested amount above the held amount fails the check.
	proof["has_seq_false_when_one_exceeds"] = registry_state.source_item_seq_has_seq_state(values, [0, 6, 0, 0]).get("has") == false

	# Holding exactly the requested amounts passes (>, not >=).
	proof["has_seq_true_when_exact_amounts"] = registry_state.source_item_seq_has_seq_state(values, [0, 5, 0, 3]).get("has") == true

	# Requesting nothing always passes.
	proof["has_seq_true_when_other_empty"] = registry_state.source_item_seq_has_seq_state(values, [0, 0, 0, 0]).get("has") == true

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_item_seq_has_seq_state(values, [0, 2, 0, 1])
	proof["has_seq_returns_one_key_envelope"] = result.size() == 1 and result.has("has")

	# The result is a real bool, not an int.
	proof["has_seq_result_is_bool"] = typeof(result.get("has")) == TYPE_BOOL

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_item_seq_has_seq_state(values, [0, 2, 0, 1])
	proof["has_seq_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_item_seq_has_seq_state(values, [0, 2, 0, 1])
	proof["has_seq_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqHasSeqProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

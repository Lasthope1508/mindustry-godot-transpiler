extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.has(Item) (N2609):
	# ItemSeq.has(Item) (ItemSeq.java:79-81):
	#     public boolean has(Item item){
	#         return values[item.id] > 0;
	# TRAP (index by item id): values is indexed by the precomputed item
	# id -- the frame guarantees a valid id, as Java would throw on an
	# out-of-range id too.

	# An item with a positive amount is held.
	var values: Array = [0, 5, 0, 3]
	proof["has_present_true"] = registry_state.source_item_seq_has_state(values, 1).get("has") == true

	# An item with amount 0 is not held.
	proof["has_absent_false"] = registry_state.source_item_seq_has_state(values, 0).get("has") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_item_seq_has_state(values, 1)
	proof["has_returns_one_key_envelope"] = result.size() == 1 and result.has("has")

	# The value is a real bool, not an int.
	proof["has_returns_bool_not_int"] = typeof(result.get("has")) == TYPE_BOOL

	# A single held item is true.
	proof["has_one_item_true"] = registry_state.source_item_seq_has_state(values, 3).get("has") == true

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_item_seq_has_state(values, 1)
	proof["has_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_item_seq_has_state(values, 1)
	proof["has_stateless_across_calls"] = third == result

	# The result carries the has key.
	proof["has_result_has_has_key"] = result.has("has")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqHasProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

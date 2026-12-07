extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.has(Item, int) (N2609):
	# ItemSeq.has(Item, int) (ItemSeq.java:92-94):
	#     public boolean has(Item item, int amount){
	#         return values[item.id] >= amount;
	# TRAP (>=, not >): holding exactly the requested amount passes --
	# the proof pins the exact-amount boundary.

	# Holding at least the requested amount is true.
	var values: Array = [0, 5, 0, 3]
	proof["has_amount_enough_true"] = registry_state.source_item_seq_has_amount_state(values, 1, 5).get("has") == true

	# Holding less than the requested amount is false.
	proof["has_amount_short_false"] = registry_state.source_item_seq_has_amount_state(values, 1, 6).get("has") == false

	# Holding exactly the requested amount is true (>=, not >).
	proof["has_amount_exact_true"] = registry_state.source_item_seq_has_amount_state(values, 3, 3).get("has") == true

	# An item with amount 0 fails any positive threshold.
	proof["has_amount_absent_false"] = registry_state.source_item_seq_has_amount_state(values, 0, 1).get("has") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_item_seq_has_amount_state(values, 1, 5)
	proof["has_amount_returns_one_key_envelope"] = result.size() == 1 and result.has("has")

	# The value is a real bool, not an int.
	proof["has_amount_returns_bool_not_int"] = typeof(result.get("has")) == TYPE_BOOL

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_item_seq_has_amount_state(values, 1, 5)
	proof["has_amount_deterministic"] = again == result

	# The result carries the has key.
	proof["has_amount_result_has_has_key"] = result.has("has")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqHasAmountProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

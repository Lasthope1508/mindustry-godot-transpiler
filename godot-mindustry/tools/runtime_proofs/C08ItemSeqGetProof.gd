extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.get(Item) (N2609):
	# ItemSeq.get(Item) (ItemSeq.java:96-98):
	#     public int get(Item item){
	#         return values[item.id];
	# TRAP (zero-filled): the values array is zero-filled, so an item
	# with nothing held reads 0 -- never null, never an error.

	# A held item returns its stored amount.
	var values: Array = [0, 5, 0, 3]
	proof["get_present_returns_amount"] = registry_state.source_item_seq_get_state(values, 1).get("amount") == 5

	# An item with amount 0 returns 0.
	proof["get_absent_returns_zero"] = registry_state.source_item_seq_get_state(values, 0).get("amount") == 0

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_item_seq_get_state(values, 1)
	proof["get_returns_one_key_envelope"] = result.size() == 1 and result.has("amount")

	# The value is a real int, not a float.
	proof["get_returns_int_not_float"] = typeof(result.get("amount")) == TYPE_INT

	# A later item id reads its own slot, not the first.
	proof["get_first_item_amount"] = registry_state.source_item_seq_get_state(values, 3).get("amount") == 3

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_item_seq_get_state(values, 1)
	proof["get_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_item_seq_get_state(values, 1)
	proof["get_stateless_across_calls"] = third == result

	# The result carries the amount key.
	proof["get_result_has_amount_key"] = result.has("amount")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqGetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.toArray() (N2623):
	# ItemSeq.toArray() (ItemSeq.java:58-71):
	#     public ItemStack[] toArray(){
	#         int count = 0;
	#         for(int value : values){
	#             if(value != 0) count++;
	#         }
	#         ItemStack[] result = new ItemStack[count];
	#         int index = 0;
	#         for(int i = 0; i < values.length; i++){
	#             if(values[i] != 0){
	#                 result[index ++] = new ItemStack(Vars.content.item(i), values[i]);
	#             }
	#         }
	#         return result;
	#     }
	# TRAP (same filter, different key): the result is identical to
	# toSeq but keyed "array" -- the proof pins the key, not just
	# the stacks.

	# Only nonzero amounts become stacks, in id order.
	var values: Array = [0, 5, 0, 3]
	var names: Array = ["copper", "lead", "scrap", "coal"]
	var result: Dictionary = registry_state.source_item_seq_to_array_state(values, names)
	var array: Array = result.get("array")
	proof["to_array_skips_zero_amounts"] = array.size() == 2
	proof["to_array_keeps_nonzero_in_order"] = array[0].get("item") == "lead" and array[1].get("item") == "coal"
	proof["to_array_stack_has_item_and_amount"] = array[0].get("amount") == 5 and array[1].get("amount") == 3

	# All-zero amounts produce an empty array.
	proof["to_array_empty_when_all_zero"] = registry_state.source_item_seq_to_array_state([0, 0], ["copper", "lead"]).get("array").is_empty()

	# The result carries exactly the one envelope key.
	proof["to_array_returns_one_key_envelope"] = result.size() == 1 and result.has("array")

	# The amounts are real ints, not floats.
	proof["to_array_amounts_are_ints"] = typeof(array[0].get("amount")) == TYPE_INT and typeof(array[1].get("amount")) == TYPE_INT

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_item_seq_to_array_state(values, names)
	proof["to_array_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_item_seq_to_array_state(values, names)
	proof["to_array_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqToArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

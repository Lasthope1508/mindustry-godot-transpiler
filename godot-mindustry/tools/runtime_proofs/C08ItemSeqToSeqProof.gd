extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.toSeq() (N2623):
	# ItemSeq.toSeq() (ItemSeq.java:50-56):
	#     public Seq<ItemStack> toSeq(){
	#         Seq<ItemStack> out = new Seq<>();
	#         for(int i = 0; i < values.length; i++){
	#             if(values[i] != 0) out.add(new ItemStack(Vars.content.item(i), values[i]));
	#         }
	#         return out;
	#     }
	# TRAP (zero skipped, not kept): an item with amount 0 produces
	# no stack at all -- the proof pins the skipped slot and the order.

	# Only nonzero amounts become stacks, in id order.
	var values: Array = [0, 5, 0, 3]
	var names: Array = ["copper", "lead", "scrap", "coal"]
	var result: Dictionary = registry_state.source_item_seq_to_seq_state(values, names)
	var seq: Array = result.get("seq")
	proof["to_seq_skips_zero_amounts"] = seq.size() == 2
	proof["to_seq_keeps_nonzero_in_order"] = seq[0].get("item") == "lead" and seq[1].get("item") == "coal"
	proof["to_seq_stack_has_item_and_amount"] = seq[0].get("amount") == 5 and seq[1].get("amount") == 3

	# All-zero amounts produce an empty Seq.
	proof["to_seq_empty_when_all_zero"] = registry_state.source_item_seq_to_seq_state([0, 0], ["copper", "lead"]).get("seq").is_empty()

	# The result carries exactly the one envelope key.
	proof["to_seq_returns_one_key_envelope"] = result.size() == 1 and result.has("seq")

	# The amounts are real ints, not floats.
	proof["to_seq_amounts_are_ints"] = typeof(seq[0].get("amount")) == TYPE_INT and typeof(seq[1].get("amount")) == TYPE_INT

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_item_seq_to_seq_state(values, names)
	proof["to_seq_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_item_seq_to_seq_state(values, names)
	proof["to_seq_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqToSeqProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

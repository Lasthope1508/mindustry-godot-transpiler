extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematic.requirements() (N2658):
	# Schematic.java:41-51:
	# public ItemSeq requirements(){
	# ItemSeq requirements = new ItemSeq();
	# tiles.each(t -> {
	# for(ItemStack stack : t.block.requirements){
	# requirements.add(stack.item, stack.amount);
	# }
	# });
	# return requirements;
	# }
	# Frame: the frame hands the precomputed
	# per-tile requirements; GD accumulates the
	# same amounts into one dictionary.

	var result: Dictionary = state.source_schematic_requirements_state([[{"item": "copper", "amount": 5}], [{"item": "copper", "amount": 3}]])
	proof["req_single_stack"] = state.source_schematic_requirements_state([[{"item": "copper", "amount": 5}]]).get("requirements") == {"copper": 5}
	proof["req_sums_same_item"] = result.get("requirements") == {"copper": 8}
	proof["req_multiple_items"] = state.source_schematic_requirements_state([[{"item": "copper", "amount": 5}, {"item": "lead", "amount": 2}]]).get("requirements") == {"copper": 5, "lead": 2}
	proof["req_empty_tiles"] = state.source_schematic_requirements_state([]).get("requirements") == {}
	proof["req_empty_tile_ignored"] = state.source_schematic_requirements_state([[], [{"item": "lead", "amount": 1}]]).get("requirements") == {"lead": 1}
	proof["req_returns_one_key_envelope"] = result.size() == 1 and result.has("requirements")
	var again: Dictionary = state.source_schematic_requirements_state([[{"item": "copper", "amount": 5}], [{"item": "copper", "amount": 3}]])
	proof["req_deterministic"] = again == result
	var third: Dictionary = state.source_schematic_requirements_state([[{"item": "copper", "amount": 5}], [{"item": "copper", "amount": 3}]])
	proof["req_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicRequirementsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- GenerateFilter.GenerateInput.set(int, int, Block, Block, Block, long) (N2719): core/src/mindustry/maps/filters/GenerateFilter.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Dictionary = {"x": 0, "y": 0, "width": 10, "height": 8, "floor": "old-floor", "block": "old-block", "overlay": "old-overlay", "packed_data": 0, "buffer": [1, 2, 3]}
	var r: Dictionary = state.source_generate_input_set_state(base, 3, 4, "stone-wall", "grass", "ore-copper", 1234567890123).get("state")
	proof["xy_set"] = r.get("x") == 3 and r.get("y") == 4
	proof["block_floor_not_swapped"] = r.get("block") == "stone-wall" and r.get("floor") == "grass"
	proof["overlay_set"] = r.get("overlay") == "ore-copper"
	proof["packed_data_set"] = r.get("packed_data") == 1234567890123
	proof["width_height_preserved"] = r.get("width") == 10 and r.get("height") == 8
	proof["buffer_preserved"] = r.get("buffer") == [1, 2, 3]
	var nulls: Dictionary = state.source_generate_input_set_state(base, 1, 1, null, "grass", null, 0).get("state")
	proof["null_block_allowed"] = nulls.get("block") == null and nulls.get("overlay") == null and nulls.get("floor") == "grass"
	proof["input_state_not_mutated"] = base.get("x") == 0 and base.get("block") == "old-block"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateInputSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

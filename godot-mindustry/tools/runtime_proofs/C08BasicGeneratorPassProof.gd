extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.pass(Intc2) (N2725): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var floor: Array = ["stone", "sand", "stone", "sand"]
	var block: Array = ["air", "wall", "air", "wall"]
	var overlay: Array = ["none", "ore", "none", "ore"]
	var done: Dictionary = state.source_basic_generator_pass_state(2, 2, floor, block, overlay, ["ice", "sand", "ice", "sand"], ["wall", "wall", "air", "air"], ["none", "none", "ore", "ore"])
	proof["pass_applies_all"] = done["floor"] == ["ice", "sand", "ice", "sand"] and done["block"] == ["wall", "wall", "air", "air"] and done["overlay"] == ["none", "none", "ore", "ore"]
	proof["pass_block_sets_conditional"] = done["block_sets"] == 2
	var same: Dictionary = state.source_basic_generator_pass_state(2, 2, floor, block, overlay, floor, block, overlay)
	proof["pass_same_block_no_set"] = same["block_sets"] == 0 and same["block"] == block
	proof["pass_overlay_always"] = done["overlay"][1] == "none" and done["overlay"][2] == "ore"
	proof["pass_floor_always"] = done["floor"][0] == "ice" and done["floor"][2] == "ice"
	proof["pass_input_unmutated"] = floor == ["stone", "sand", "stone", "sand"] and block == ["air", "wall", "air", "wall"] and overlay == ["none", "ore", "none", "ore"]
	var empty: Dictionary = state.source_basic_generator_pass_state(0, 0, [], [], [], [], [], [])
	proof["pass_empty_grid"] = empty["floor"] == [] and empty["block_sets"] == 0
	proof["pass_four_keys"] = done.size() == 4 and done.has("block_sets")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorPassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

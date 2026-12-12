extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.blend(Block, Block, float) (N2717): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var floor: Array = []
	var block: Array = []
	for i in range(25):
		floor.append("sand")
		block.append("air")
	floor[12] = "grass"
	var result: Dictionary = state.source_basic_generator_blend_state(5, 5, floor, block, "grass", "dirt", 1.5)
	proof["blend_radius_fill"] = result["floor"][6] == "dirt" and result["floor"][11] == "dirt" and result["floor"][18] == "dirt"
	proof["blend_source_kept"] = result["floor"][12] == "grass" and result["floor"][10] == "sand"
	var exact: Dictionary = state.source_basic_generator_blend_state(5, 5, floor, block, "grass", "dirt", 2.0)
	proof["blend_exact_radius_included"] = exact["floor"][10] == "dirt" and exact["floor"][2] == "dirt"
	proof["blend_diag_excluded"] = exact["floor"][5] == "sand" and exact["floor"][0] == "sand"
	var sand_floor: Array = []
	var grass_block: Array = []
	for i in range(25):
		sand_floor.append("sand")
		grass_block.append("air")
	grass_block[12] = "grass"
	var by_block: Dictionary = state.source_basic_generator_blend_state(5, 5, sand_floor, grass_block, "grass", "dirt", 1.0)
	proof["blend_block_source"] = by_block["floor"][11] == "dirt" and by_block["floor"][6] == "sand" and by_block["floor"][12] == "dirt"
	var chain: Dictionary = state.source_basic_generator_blend_state(3, 1, ["grass", "sand", "sand"], ["air", "air", "air"], "grass", "grass", 1.0)
	proof["blend_live_chain"] = chain["floor"] == ["grass", "grass", "grass"]
	var negative: Dictionary = state.source_basic_generator_blend_state(5, 5, floor, block, "grass", "dirt", -1.0)
	proof["blend_negative_radius"] = negative["floor"] == floor
	var zero: Dictionary = state.source_basic_generator_blend_state(5, 5, sand_floor, grass_block, "grass", "dirt", 0.0)
	proof["blend_zero_radius_block_source"] = zero["floor"][12] == "dirt" and zero["floor"][11] == "sand"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorBlendProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.nearAir(int, int) (N2689): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var grid: Dictionary = {}
	for gx in range(3):
		for gy in range(3):
			grid[str(gx) + "," + str(gy)] = "stone"
	var cardinal: Dictionary = grid.duplicate()
	cardinal["1,0"] = "air"
	proof["near_air_cardinal_air"] = state.source_basic_generator_near_air_state(cardinal, 1, 1, "air").get("near_air") == true
	var diag: Dictionary = grid.duplicate()
	diag["2,2"] = "air"
	proof["near_air_diagonal_only"] = state.source_basic_generator_near_air_state(diag, 1, 1, "air").get("near_air") == false
	proof["near_air_all_wall"] = state.source_basic_generator_near_air_state(grid, 1, 1, "air").get("near_air") == false
	proof["near_air_missing_neighbours"] = state.source_basic_generator_near_air_state({"0,0": "air"}, 0, 0, "air").get("near_air") == false
	var center: Dictionary = grid.duplicate()
	center["1,1"] = "air"
	proof["near_air_center_air_only"] = state.source_basic_generator_near_air_state(center, 1, 1, "air").get("near_air") == false
	proof["near_air_empty_grid"] = state.source_basic_generator_near_air_state({}, 5, 5, "air").get("near_air") == false
	var result: Dictionary = state.source_basic_generator_near_air_state(cardinal, 1, 1, "air")
	proof["near_air_bool_type"] = typeof(result.get("near_air")) == TYPE_BOOL
	proof["near_air_one_key"] = result.size() == 1 and result.has("near_air")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorNearAirProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

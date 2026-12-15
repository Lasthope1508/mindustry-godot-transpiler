extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BlankPlanetGenerator.generate(Tiles, Sector, WorldParams) (N2785)
	var tiles: Dictionary = {"width": 4, "height": 4}
	var sector: Dictionary = {"id": 7}
	var params: Dictionary = {"seed_offset": 3}
	var result: Dictionary = state.source_blank_planet_generator_generate_state(tiles, sector, params, 7, 3, 0)
	proof["blank_tiles_identity"] = is_same(result.get("tiles"), tiles)
	proof["blank_sector_identity"] = is_same(result.get("sector"), sector)
	proof["blank_seed_sum"] = result.get("seed") == 10
	var offset: Dictionary = state.source_blank_planet_generator_generate_state(tiles, sector, params, 7, 100, 0)
	proof["blank_seed_offset_applies"] = offset.get("seed") == 107
	var base: Dictionary = state.source_blank_planet_generator_generate_state(tiles, sector, params, 7, 3, 1000)
	proof["blank_base_seed_applies"] = base.get("seed") == 1010
	var ops: Array = result.get("ops")
	proof["blank_fill_before_generate"] = ops.size() == 2 and ops[0][0] == "tiles_fill" and ops[1][0] == "generate"
	proof["blank_generate_params_identity"] = is_same(ops[1][1], tiles) and is_same(ops[1][2], params)
	proof["blank_ops_order"] = ops[0][0] == "tiles_fill" and is_same(ops[0][1], tiles) and ops[1][0] == "generate"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BlankPlanetGeneratorGenerateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

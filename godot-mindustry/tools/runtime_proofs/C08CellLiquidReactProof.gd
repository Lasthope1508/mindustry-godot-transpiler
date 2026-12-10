extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _arr_eq(actual: Array, expected: Array) -> bool:
	if actual.size() != expected.size():
		return false
	for i in range(actual.size()):
		if int(actual[i]) != int(expected[i]):
			return false
	return true


func _ready() -> void:
	var proof: Dictionary = {}


	# --- CellLiquid.react(Liquid, float, Tile, float, float)
	# (N2685, core/src/mindustry/type/CellLiquid.java:95-100)
	var one: float = 1.0
	var zero: float = one - one
	var neg_zero: float = -zero
	proof["cell_liquid_react_match_returns_amount"] = state.source_cell_liquid_react_state("water", "water", 5.0, true, 0.0, 0.0).get("react") == 5.0
	proof["cell_liquid_react_mismatch_zero"] = state.source_cell_liquid_react_state("oil", "water", 5.0, true, 0.0, 0.0).get("react") == 0.0
	proof["cell_liquid_react_null_target_zero"] = state.source_cell_liquid_react_state("water", null, 5.0, true, 0.0, 0.0).get("react") == 0.0
	proof["cell_liquid_react_negative_amount_match"] = state.source_cell_liquid_react_state("water", "water", -3.5, true, 0.0, 0.0).get("react") == -3.5
	var neg_result: float = state.source_cell_liquid_react_state("water", "water", neg_zero, true, 0.0, 0.0).get("react")
	proof["cell_liquid_react_negative_zero_match_sign"] = neg_result == 0.0 and atan2(neg_result, -1.0) < 0.0
	var pos_result: float = state.source_cell_liquid_react_state("oil", "water", neg_zero, true, 0.0, 0.0).get("react")
	proof["cell_liquid_react_mismatch_positive_zero_sign"] = pos_result == 0.0 and atan2(pos_result, -1.0) > 0.0
	proof["cell_liquid_react_match_ignores_tile_position"] = state.source_cell_liquid_react_state("water", "water", 2.5, false, -123.25, 987.5).get("react") == 2.5
	proof["cell_liquid_react_empty_other_no_match"] = state.source_cell_liquid_react_state("", "water", 5.0, true, 0.0, 0.0).get("react") == 0.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CellLiquidReactProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

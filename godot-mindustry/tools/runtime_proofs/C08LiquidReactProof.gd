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


	# --- Liquid.react(Liquid, float, Tile, float, float)
	# (N2685, core/src/mindustry/type/Liquid.java:157-159)
	var one: float = 1.0
	var zero: float = one - one
	var neg_zero: float = -zero
	proof["liquid_react_basic_zero"] = state.source_liquid_react_state("water", 5.0, true, 0.0, 0.0).get("react") == 0.0
	proof["liquid_react_negative_amount_zero"] = state.source_liquid_react_state("oil", -3.5, true, 1.0, 2.0).get("react") == 0.0
	var sign_result: float = state.source_liquid_react_state("water", neg_zero, true, 0.0, 0.0).get("react")
	proof["liquid_react_positive_zero_sign"] = sign_result == 0.0 and atan2(sign_result, -1.0) > 0.0
	proof["liquid_react_large_amount_zero"] = state.source_liquid_react_state("slag", 1000000.0, true, 0.0, 0.0).get("react") == 0.0
	proof["liquid_react_tile_absent_zero"] = state.source_liquid_react_state("water", 5.0, false, 0.0, 0.0).get("react") == 0.0
	proof["liquid_react_position_ignored"] = state.source_liquid_react_state("water", 5.0, true, -123.25, 987.5).get("react") == 0.0
	proof["liquid_react_empty_other_zero"] = state.source_liquid_react_state("", 5.0, true, 0.0, 0.0).get("react") == 0.0
	proof["liquid_react_result_is_float"] = typeof(state.source_liquid_react_state("water", 5.0, true, 0.0, 0.0).get("react")) == TYPE_FLOAT

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidReactProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

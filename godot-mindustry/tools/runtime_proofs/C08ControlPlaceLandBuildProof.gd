extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.placeLandBuild(Building) (N2750, core/src/mindustry/core/Control.java)
	var block: Dictionary = {"name": "core-shard"}
	var team: Dictionary = {"id": 1}
	var build: Dictionary = {"block": block, "team": team, "rotation": 2, "x": 12.5, "y": -3.25, "block_size": 3}
	var r: Dictionary = state.source_control_place_land_build_state(build)
	var ops: Array = r.get("ops")
	proof["check_ops_order"] = ops.size() == 4 and ops[0][0] == "set_block" and ops[1][0] == "dropped" and ops[2][0] == "core_build_block_effect" and ops[3][0] == "place_effect"
	proof["check_set_block_args"] = is_same(ops[0][1], block) and is_same(ops[0][2], team) and ops[0][3] == 2
	proof["check_supplier_is_build"] = is_same(ops[0][4], build)
	proof["check_dropped_after_set"] = is_same(ops[1][1], build)
	proof["check_core_effect_args"] = ops[2][1] == 12.5 and ops[2][2] == -3.25 and ops[2][3] == 0.0 and is_same(ops[2][4], block)
	proof["check_place_effect_args"] = ops[3][1] == 12.5 and ops[3][2] == -3.25 and ops[3][3] == 3
	proof["check_block_identity"] = is_same(ops[0][1], ops[2][4])
	proof["check_result_keys"] = r.keys() == ["ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlPlaceLandBuildProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

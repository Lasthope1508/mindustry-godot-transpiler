extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.forcePlaceAll() (N2750, core/src/mindustry/core/Control.java)
	var block: Dictionary = {"name": "core-shard"}
	var team: Dictionary = {"id": 1}
	var b1: Dictionary = {"block": block, "team": team, "rotation": 0, "x": 1.0, "y": 2.0, "block_size": 3}
	var b2: Dictionary = {"block": block, "team": team, "rotation": 1, "x": 4.0, "y": 5.0, "block_size": 3}
	var cfg: Dictionary = {"mode": "on"}
	var r: Dictionary = state.source_control_force_place_all_state([b1, b2], [[b2, cfg]])
	var ops: Array = r.get("ops")
	proof["check_place_then_configure_order"] = ops.size() == 9 and ops[8][0] == "configure_any"
	proof["check_two_builds_visited_order"] = is_same(ops[0][4], b1) and is_same(ops[4][4], b2)
	proof["check_both_cleared"] = r.get("to_be_placed_cleared") == true and r.get("to_be_placed_configs_cleared") == true
	var empty: Dictionary = state.source_control_force_place_all_state([], [])
	proof["check_empty_still_clears"] = empty.get("to_be_placed_cleared") == true and empty.get("to_be_placed_configs_cleared") == true
	proof["check_empty_no_ops"] = empty.get("ops").is_empty()
	proof["check_config_identity"] = is_same(ops[8][1], b2) and is_same(ops[8][2], cfg)
	proof["check_supplier_identity"] = is_same(ops[0][4], b1) and is_same(ops[1][1], b1)
	proof["check_result_keys"] = r.keys() == ["ops", "to_be_placed_cleared", "to_be_placed_configs_cleared"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlForcePlaceAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.configurePlaced() (N2750, core/src/mindustry/core/Control.java)
	var b1: Dictionary = {"id": 1}
	var b2: Dictionary = {"id": 2}
	var cfg: Dictionary = {"mode": "on"}
	var r: Dictionary = state.source_control_configure_placed_state([[b1, cfg], [b2, null], [b1, cfg]])
	var ops: Array = r.get("ops")
	proof["check_ops_order"] = ops.size() == 3 and ops[0][0] == "configure_any" and ops[1][0] == "configure_any" and ops[2][0] == "configure_any"
	proof["check_config_identity"] = is_same(ops[0][2], cfg)
	proof["check_null_config_still_op"] = ops[1][2] == null
	proof["check_build_identity"] = is_same(ops[0][1], b1) and is_same(ops[1][1], b2)
	proof["check_cleared"] = r.get("cleared") == true
	var empty: Dictionary = state.source_control_configure_placed_state([])
	proof["check_empty_clears_no_ops"] = empty.get("cleared") == true and empty.get("ops").is_empty()
	proof["check_duplicate_pairs_kept"] = is_same(ops[2][1], b1) and is_same(ops[2][2], cfg)
	proof["check_result_keys"] = r.keys() == ["ops", "cleared"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlConfigurePlacedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

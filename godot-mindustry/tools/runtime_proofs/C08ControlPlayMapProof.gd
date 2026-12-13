extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.playMap(Map, Rules) (N2737, core/src/mindustry/core/Control.java)
	var map_desc: Dictionary = {"name": "groundZero"}
	var rules_desc: Dictionary = {"waves": true}
	var r: Dictionary = state.source_control_play_map_state(map_desc, rules_desc)
	proof["control_play_map_delegate"] = r.get("delegate") == "play_map"
	proof["control_play_map_map_identity"] = is_same(r.get("map"), map_desc)
	proof["control_play_map_rules_identity"] = is_same(r.get("rules"), rules_desc)
	proof["control_play_map_playtest_false"] = r.get("playtest") == false
	proof["control_play_map_null_map"] = state.source_control_play_map_state(null, rules_desc).get("map") == null
	proof["control_play_map_null_rules"] = state.source_control_play_map_state(map_desc, null).get("rules") == null
	proof["control_play_map_shape"] = r.keys() == ["delegate", "map", "rules", "playtest"]
	proof["control_play_map_playtest_bool"] = typeof(r.get("playtest")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlPlayMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ctx := {"savecreate": true, "invalid_map": false, "map_name": "Ancient Caldera", "date_string": "Dec 17 7:47", "dialog_present": true}
	var normal := state.source_control_play_map_playtest_state("map1", "rules1", false, ctx)
	var ops: Array = normal.get("ops")
	proof["load_and_order"] = ops[0] == ["load_and_begin"] and ops[1] == ["logic_reset"] and ops[2] == ["world_load_map", "map1", "rules1"] and ops[3] == ["rules_set", "rules1"] and ops.has(["logic_play"]) and ops.has(["fire_new_game"])
	var playtest := state.source_control_play_map_playtest_state("map1", "rules1", true, ctx)
	proof["playtest_flag_sets_map"] = playtest.get("playtesting_map") == "map1" and normal.get("playtesting_map") == null
	proof["sector_editor_cleared"] = normal.get("sector") == null and normal.get("editor") == false and ops.has(["rules_sector", null]) and ops.has(["rules_editor", false])
	var no_savecreate := state.source_control_play_map_playtest_state("map1", "rules1", false, {"savecreate": false, "invalid_map": false})
	var invalid := state.source_control_play_map_playtest_state("map1", "rules1", false, {"savecreate": true, "invalid_map": true, "map_name": "M", "date_string": "D"})
	proof["save_create_guard"] = normal.get("save_added") != null and no_savecreate.get("save_added") == null and no_savecreate.get("ops").has(["save_guard_evaluated", 1]) and invalid.get("save_added") == null and invalid.get("ops").has(["save_guard_evaluated", 2]) and playtest.get("save_added") == null and playtest.get("ops").has(["save_guard_evaluated", 3])
	proof["save_name_format"] = normal.get("save_added") == "Ancient Caldera Dec 17 7:47" and ops.has(["add_save", "Ancient Caldera Dec 17 7:47"])
	var invalid_playtest := state.source_control_play_map_playtest_state("map1", "rules1", true, {"savecreate": true, "invalid_map": true, "dialog_present": true})
	proof["invalid_playtest_resume"] = invalid_playtest.get("resumed") == true and invalid_playtest.get("ops").has(["resume_after_playtest", "map1"])
	var no_dialog := state.source_control_play_map_playtest_state("map1", "rules1", true, {"invalid_map": true, "dialog_present": false})
	proof["dialog_to_front"] = invalid_playtest.get("ops").has(["dialog_to_front"]) and not no_dialog.get("ops").has(["dialog_to_front"]) and no_dialog.get("resumed") == true
	proof["invalid_non_playtest_no_resume"] = invalid.get("resumed") == false and not invalid.get("ops").has(["resume_after_playtest", "map1"])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlPlayMapPlaytestProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var resumed: Dictionary = state.source_control_resume_state("paused", false, true, false, false, true)
	proof["paused_resumes"] = resumed.get("state_name") == "playing" and resumed.get("state_set") == "playing"
	var blocked: Dictionary = state.source_control_resume_state("paused", true, true, false, false, true)
	proof["was_paused_blocks"] = blocked.get("state_name") == "paused" and blocked.get("state_set") == null
	var playing: Dictionary = state.source_control_resume_state("playing", false, true, false, false, true)
	proof["playing_no_set"] = playing.get("state_name") == "playing" and playing.get("state_set") == null
	var menu: Dictionary = state.source_control_resume_state("menu", false, true, false, false, true)
	proof["menu_no_set"] = menu.get("state_name") == "menu" and menu.get("state_set") == null
	var off: Dictionary = state.source_control_resume_state("paused", false, false, false, false, true)
	proof["setting_off_blocks"] = off.get("state_name") == "paused"
	var net: Dictionary = state.source_control_resume_state("paused", false, true, true, false, true)
	proof["net_active_blocks"] = net.get("state_name") == "paused"
	var disabled: Dictionary = state.source_control_resume_state("paused", false, true, false, true, true)
	proof["pause_disabled_blocks"] = disabled.get("state_name") == "paused"
	proof["background_always_cleared"] = resumed.get("background_paused") == false and blocked.get("background_paused") == false and menu.get("background_paused") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlResumeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

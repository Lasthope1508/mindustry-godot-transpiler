extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var playing: Dictionary = state.source_control_pause_state(true, false, false, "playing", false, false)
	proof["playing_pauses"] = playing.get("state_name") == "paused" and playing.get("state_set") == "paused"
	var paused: Dictionary = state.source_control_pause_state(true, false, false, "paused", false, false)
	proof["paused_snapshot"] = paused.get("was_paused") == true and paused.get("state_set") == null and paused.get("state_name") == "paused"
	var menu: Dictionary = state.source_control_pause_state(true, false, false, "menu", true, false)
	proof["menu_no_set"] = menu.get("state_name") == "menu" and menu.get("state_set") == null and menu.get("was_paused") == false
	var off: Dictionary = state.source_control_pause_state(false, false, false, "playing", false, false)
	proof["setting_off_noop"] = off.get("state_name") == "playing" and off.get("background_paused") == false
	var net: Dictionary = state.source_control_pause_state(true, true, false, "playing", false, false)
	proof["net_active_noop"] = net.get("state_name") == "playing" and net.get("state_set") == null
	var disabled: Dictionary = state.source_control_pause_state(true, false, true, "playing", false, false)
	proof["pause_disabled_noop"] = disabled.get("state_name") == "playing" and disabled.get("background_paused") == false
	var kept: Dictionary = state.source_control_pause_state(false, false, false, "paused", true, true)
	proof["was_paused_kept_outside"] = kept.get("was_paused") == true and kept.get("background_paused") == true
	proof["background_flag_set"] = playing.get("background_paused") == true and paused.get("background_paused") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlPauseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

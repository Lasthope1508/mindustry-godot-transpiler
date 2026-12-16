extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_control_create_player_state("bob", "default", "en_US", 12345, true, true)
	proof["cp_locale_default_substituted"] = r0.get("player").get("locale") == "en_US"
	var r1: Dictionary = state.source_control_create_player_state("amy", "fr_FR", "en_US", 9, false, false)
	proof["cp_locale_kept"] = r1.get("player").get("locale") == "fr_FR"
	var r2: Dictionary = state.source_control_create_player_state("cy", "Default", "en_US", 9, false, false)
	proof["cp_locale_case_sensitive"] = r2.get("player").get("locale") == "Default"
	proof["cp_mobile_input"] = r0.get("input_kind") == "MobileInput"
	proof["cp_desktop_input"] = r1.get("input_kind") == "DesktopInput"
	proof["cp_add_only_in_game"] = r0.get("player_added") == true and r1.get("player_added") == false and not r1.get("ops").has(["player_add"])
	proof["cp_event_always_last"] = r0.get("ops")[r0.get("ops").size() - 1] == ["events_on_client_load"] and r1.get("ops")[r1.get("ops").size() - 1] == ["events_on_client_load"]
	proof["cp_name_color_passthrough"] = r0.get("player").get("name") == "bob" and r0.get("player").get("color") == 12345
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlCreatePlayerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

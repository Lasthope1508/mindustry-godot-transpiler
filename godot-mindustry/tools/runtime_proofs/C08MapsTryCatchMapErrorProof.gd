extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_maps_try_catch_map_error_state(false, null)
	proof["try_catch_success"] = ok.get("shown_key") == "" and ok.get("shown_kind") == "" and ok.get("ops", []).size() == 1
	var legacy: Dictionary = state.source_maps_try_catch_map_error_state(true, "Outdated legacy map format")
	proof["try_catch_legacy"] = legacy.get("shown_key") == "@editor.errornot" and legacy.get("shown_kind") == "show_error_message"
	var header: Dictionary = state.source_maps_try_catch_map_error_state(true, "Incorrect header!")
	proof["try_catch_header"] = header.get("shown_key") == "@editor.errorheader"
	var header_sub: Dictionary = state.source_maps_try_catch_map_error_state(true, "java.io.IOException: Incorrect header! expected msav")
	proof["try_catch_header_substring"] = header_sub.get("shown_key") == "@editor.errorheader"
	var other: Dictionary = state.source_maps_try_catch_map_error_state(true, "boom")
	proof["try_catch_other_message"] = other.get("shown_key") == "@editor.errorload" and other.get("shown_kind") == "show_exception"
	var null_msg: Dictionary = state.source_maps_try_catch_map_error_state(true, null)
	proof["try_catch_null_message"] = null_msg.get("shown_key") == "@editor.errorload" and null_msg.get("shown_kind") == "show_exception"
	proof["try_catch_log_err_first"] = legacy.get("ops", [])[1].get("op") == "log_err" and legacy.get("ops", [])[0].get("op") == "run"
	var legacy_near: Dictionary = state.source_maps_try_catch_map_error_state(true, "Outdated legacy map format!")
	proof["try_catch_legacy_exact_only"] = legacy_near.get("shown_key") == "@editor.errorload"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsTryCatchMapErrorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

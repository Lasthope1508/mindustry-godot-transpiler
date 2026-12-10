extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- GenerateFilter.icon() (N2667):
	# maps/filters/GenerateFilter.java:
	# public char icon(){
	# return '\0';
	# }
	# The base icon is the '\0' sentinel (no icon): the only
	# consumer (MapGenerateDialog.java:349) renders it as the empty
	# string. Godot replaces a NUL char with U+FFFD (verified live
	# 2026-12-10), so the sentinel must NOT travel as char(0).

	var result: Dictionary = state.source_generate_filter_icon_state()
	var again: Dictionary = state.source_generate_filter_icon_state()
	var _interleaved: Dictionary = state.source_blend_filter_icon_state()

	var third: Dictionary = state.source_generate_filter_icon_state()
	proof["generate_filter_icon_returns_empty"] = result.get("icon") == ""
	proof["generate_filter_icon_returns_one_key_envelope"] = result.size() == 1 and result.has("icon")
	proof["generate_filter_icon_returns_string"] = typeof(result.get("icon")) == TYPE_STRING
	proof["generate_filter_icon_zero_length"] = result.get("icon", "?").length() == 0
	proof["generate_filter_icon_deterministic"] = again == result
	proof["generate_filter_icon_stateless_across_calls"] = third == result
	proof["generate_filter_icon_result_has_icon_key"] = result.has("icon")
	proof["generate_filter_icon_not_null_char"] = result.get("icon") != char(0)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterIconProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

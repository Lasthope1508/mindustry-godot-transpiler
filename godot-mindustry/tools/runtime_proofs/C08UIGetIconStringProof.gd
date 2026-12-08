extends Node

const state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UI.getIcon(String, String) (N2613):
	# UI.java:283-284:
	# public TextureRegionDrawable getIcon(String name, String def){
	# if(Icon.icons.containsKey(name)) return Icon.icons.get(name);
	# return getIcon(def);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_ui_get_icon_string_state("check", "error", true, "check-icon", "error-icon")
	proof["icon_string_returns_icon_when_present"] = result.get("icon") == "check-icon"
	var absent: Dictionary = state.source_ui_get_icon_string_state("missing", "error", false, "", "error-icon")
	proof["icon_string_falls_back_to_default_when_absent"] = absent.get("icon") == "error-icon"
	var stale: Dictionary = state.source_ui_get_icon_string_state("missing", "error", false, "stale-icon", "error-icon")
	proof["icon_string_absent_ignores_icon_value"] = stale.get("icon") == "error-icon"
	var other_fb: Dictionary = state.source_ui_get_icon_string_state("check", "error", true, "check-icon", "other-icon")
	proof["icon_string_present_ignores_fallback"] = other_fb.get("icon") == "check-icon"
	proof["icon_string_is_string"] = typeof(result.get("icon")) == TYPE_STRING
	proof["icon_string_returns_one_key_envelope"] = result.size() == 1 and result.has("icon")
	var again: Dictionary = state.source_ui_get_icon_string_state("check", "error", true, "check-icon", "error-icon")
	proof["icon_string_deterministic"] = again == result
	var third: Dictionary = state.source_ui_get_icon_string_state("check", "error", true, "check-icon", "error-icon")
	proof["icon_string_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UIGetIconStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

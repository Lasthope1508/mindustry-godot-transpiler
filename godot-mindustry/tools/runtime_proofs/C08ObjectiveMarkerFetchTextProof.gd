extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.ObjectiveMarker.fetchText(String) (N2658):
	# MapObjectives.java:778-802:
	# public static String fetchText(String text){
	# if(text == null) return "";
	# if(text.startsWith("@")){
	# String key = text.substring(1);
	# ...
	# return UI.formatIcons(out);
	# }else{
	# return UI.formatIcons(text);
	# }
	# }
	# Frame: the locale/bundle resolution hands
	# precomputed strings; GD picks per the chain
	# and applies formatIcons via SourceUIState
	# (N2641). Icon code 65 is "A" (the
	# formatIcons proof pin).

	var icons := {"copper": 65}
	var result: Dictionary = state.source_map_objectives_objective_marker_fetch_text_state("@key", true, "mob :copper:", null, "bund :copper:", "bb", icons, {})
	proof["fetch_null_empty"] = state.source_map_objectives_objective_marker_fetch_text_state(null, false, null, null, "bm", "bb", icons, {}).get("text") == ""
	proof["fetch_plain_formatted"] = state.source_map_objectives_objective_marker_fetch_text_state("ore :copper:", false, null, null, "bm", "bb", icons, {}).get("text") == "ore A"
	proof["fetch_mobile_variant"] = result.get("text") == "mob A"
	proof["fetch_mobile_base_fallback"] = state.source_map_objectives_objective_marker_fetch_text_state("@key", true, null, "base :copper:", "bund :copper:", "bb", icons, {}).get("text") == "base A"
	proof["fetch_mobile_bundle_fallback"] = state.source_map_objectives_objective_marker_fetch_text_state("@key", true, null, null, "bund :copper:", "bb", icons, {}).get("text") == "bund A"
	proof["fetch_non_mobile"] = state.source_map_objectives_objective_marker_fetch_text_state("@key", false, null, "nb :copper:", "bm", "nbb", icons, {}).get("text") == "nb A" and state.source_map_objectives_objective_marker_fetch_text_state("@key", false, null, null, "bm", "nbb", icons, {}).get("text") == "nbb"
	proof["fetch_returns_one_key_envelope"] = result.size() == 1 and result.has("text")
	var again: Dictionary = state.source_map_objectives_objective_marker_fetch_text_state("@key", true, "mob :copper:", null, "bund :copper:", "bb", icons, {})
	proof["fetch_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ObjectiveMarkerFetchTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

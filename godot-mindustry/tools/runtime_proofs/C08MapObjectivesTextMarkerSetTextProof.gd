extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.TextMarker.setText(String, boolean) (N2721, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"text": "before", "fetched_text": "beforef", "flags": 3}
	proof["map_objectives_text_marker_set_text_fetch_true"] = state.source_map_objectives_text_marker_set_text_state(base, "@wave", true, "Wave").get("marker") == {"text": "@wave", "fetched_text": "Wave", "flags": 3}
	proof["map_objectives_text_marker_set_text_fetch_false"] = state.source_map_objectives_text_marker_set_text_state(base, "raw", false, "ignored").get("marker").get("fetched_text") == "raw"
	proof["map_objectives_text_marker_set_text_null_no_fetch"] = state.source_map_objectives_text_marker_set_text_state(base, null, false, "ignored").get("marker").get("fetched_text") == null
	proof["map_objectives_text_marker_set_text_null_fetch"] = state.source_map_objectives_text_marker_set_text_state(base, null, true, "").get("marker").get("text") == null and state.source_map_objectives_text_marker_set_text_state(base, null, true, "").get("marker").get("fetched_text") == ""
	proof["map_objectives_text_marker_set_text_empty_text"] = state.source_map_objectives_text_marker_set_text_state(base, "", true, "").get("marker").get("fetched_text") == ""
	proof["map_objectives_text_marker_set_text_no_fetch_ignores_precomputed"] = state.source_map_objectives_text_marker_set_text_state(base, "one", false, "two").get("marker").get("fetched_text") == "one"
	proof["map_objectives_text_marker_set_text_preserves_other_fields"] = state.source_map_objectives_text_marker_set_text_state(base, "one", true, "two").get("marker").get("flags") == 3
	proof["map_objectives_text_marker_set_text_input_untouched"] = base.get("text") == "before" and base.get("fetched_text") == "beforef"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesTextMarkerSetTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

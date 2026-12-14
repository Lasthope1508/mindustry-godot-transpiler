extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var marker := {"token": "m"}
	var de: Dictionary = state.source_map_objectives_prepare_texture_state(marker, "logic_display", true, true, true)
	proof["display_disposed_error"] = de.get("branch") == "display_error" and de.get("calls") == [["set_texture", "error"]]
	var dp: Dictionary = state.source_map_objectives_prepare_texture_state(marker, "logic_display", true, true, false)
	proof["display_ok_process"] = dp.get("branch") == "display_process" and dp.get("calls") == [["process_commands"]]
	var ce: Dictionary = state.source_map_objectives_prepare_texture_state(marker, "canvas", true, false, true)
	proof["canvas_null_error"] = ce.get("branch") == "canvas_error" and ce.get("calls") == [["set_texture", "error"]]
	proof["canvas_disposed_not_evaluated"] = ce.get("disposed_evaluated") == false and ce.get("added_evaluated") == true
	var cu: Dictionary = state.source_map_objectives_prepare_texture_state(marker, "canvas", true, true, false)
	proof["canvas_ok_update"] = cu.get("branch") == "canvas_update" and cu.get("calls") == [["update_texture"]]
	var na: Dictionary = state.source_map_objectives_prepare_texture_state(marker, "canvas", false, true, false)
	proof["not_added_none"] = na.get("branch") == "none" and na.get("calls").is_empty()
	var other: Dictionary = state.source_map_objectives_prepare_texture_state(marker, "other", true, true, false)
	proof["other_none_no_eval"] = other.get("branch") == "none" and other.get("added_evaluated") == false
	proof["marker_identity"] = is_same(de.get("marker"), marker)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesPrepareTextureProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var marker := {"texture_value": "old"}
	var texture := {"token": "tex"}
	var region := {"token": "region"}
	var lookup := {"token": "lookup"}
	var result: Dictionary = state.source_map_objectives_texture_marker_set_texture_state(marker, texture, false, null, lookup)
	proof["texture_value_set"] = is_same(result.get("marker").get("texture_value"), texture)
	proof["input_not_mutated"] = marker.get("texture_value") == "old"
	var headless: Dictionary = state.source_map_objectives_texture_marker_set_texture_state(marker, texture, true, region, lookup)
	proof["headless_no_lookup"] = headless.get("calls").is_empty() and headless.get("created_fetched_region") == false
	proof["headless_region_identity"] = is_same(headless.get("fetched_region"), region)
	proof["lookup_call"] = result.get("calls").size() == 1 and result.get("calls")[0][0] == "lookup_region" and is_same(result.get("calls")[0][1], texture)
	proof["created_when_null"] = result.get("created_fetched_region") == true
	proof["fetched_is_lookup"] = is_same(result.get("fetched_region"), lookup)
	var existing: Dictionary = state.source_map_objectives_texture_marker_set_texture_state(marker, texture, false, region, lookup)
	proof["existing_not_created"] = existing.get("created_fetched_region") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesTextureMarkerSetTextureProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.prePublish() (N2757, core/src/mindustry/maps/Map.java)
	var tags: Dictionary = {"name": "m"}
	var editor_tags: Dictionary = {"name": "m", "author": "old"}
	var result: Dictionary = state.source_map_pre_publish_state(tags, editor_tags, "lasthope")
	proof["map_pre_publish_result_true"] = result.get("result") == true
	proof["map_pre_publish_tags_author"] = result.get("tags").get("author") == "lasthope"
	proof["map_pre_publish_editor_author"] = result.get("editor_tags").get("author") == "lasthope"
	proof["map_pre_publish_ops_order"] = [result.get("ops")[0].get("op"), result.get("ops")[1].get("op"), result.get("ops")[2].get("op")] == ["tags_put", "editor_tags_put", "editor_save"]
	proof["map_pre_publish_ops_values"] = result.get("ops")[0].get("value") == "lasthope" and result.get("ops")[1].get("key") == "author"
	proof["map_pre_publish_inputs_not_mutated"] = not tags.has("author") and editor_tags.get("author") == "old"
	proof["map_pre_publish_other_tags_kept"] = result.get("tags").get("name") == "m" and result.get("editor_tags").get("name") == "m"
	proof["map_pre_publish_result_keys"] = result.keys() == ["tags", "editor_tags", "ops", "result"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPrePublishProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

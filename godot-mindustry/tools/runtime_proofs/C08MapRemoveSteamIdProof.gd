extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_map_remove_steam_id_state({"name": "x", "steamid": "1"}, {"steamid": "1"}, false)
	proof["tags_removed"] = r1.get("tags") == {"name": "x"}
	proof["editor_tags_removed"] = r1.get("editor_tags") == {}
	proof["saved_ok"] = r1.get("editor_saved") == true and r1.get("log_error") == false
	proof["no_event"] = r1.get("map_publish_event_fired") == false
	var r2: Dictionary = state.source_map_remove_steam_id_state({"steamid": "1"}, {}, true)
	proof["save_throw_logged"] = r2.get("editor_saved") == false and r2.get("log_error") == true and r2.get("tags") == {}
	var r3: Dictionary = state.source_map_remove_steam_id_state({"name": "x"}, {}, false)
	proof["absent_noop"] = r3.get("tags") == {"name": "x"} and r3.get("editor_tags") == {}
	proof["other_keys_kept"] = r1.get("tags").has("name")
	var input_tags: Dictionary = {"steamid": "1"}
	state.source_map_remove_steam_id_state(input_tags, {}, false)
	proof["input_not_mutated"] = input_tags == {"steamid": "1"}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapRemoveSteamIdProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

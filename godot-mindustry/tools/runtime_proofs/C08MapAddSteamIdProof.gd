extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_map_add_steam_id_state({"name": "x"}, {}, "123", false)
	proof["tags_put"] = r1.get("tags") == {"name": "x", "steamid": "123"}
	proof["editor_tags_put"] = r1.get("editor_tags") == {"steamid": "123"}
	proof["saved_ok"] = r1.get("editor_saved") == true and r1.get("log_error") == false
	proof["event_fired"] = r1.get("map_publish_event_fired") == true
	var r2: Dictionary = state.source_map_add_steam_id_state({}, {}, "9", true)
	proof["save_throw_logged"] = r2.get("editor_saved") == false and r2.get("log_error") == true and r2.get("tags") == {"steamid": "9"}
	proof["event_after_throw"] = r2.get("map_publish_event_fired") == true
	var r3: Dictionary = state.source_map_add_steam_id_state({"steamid": "old"}, {"steamid": "old"}, "new", false)
	proof["overwrite_existing"] = r3.get("tags").get("steamid") == "new" and r3.get("editor_tags").get("steamid") == "new"
	var input_tags: Dictionary = {"name": "x"}
	state.source_map_add_steam_id_state(input_tags, {}, "1", false)
	proof["input_not_mutated"] = input_tags == {"name": "x"}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapAddSteamIdProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

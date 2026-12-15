extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tiles: Array = [{"is_core": true, "team_id": 1, "is_spawn": false}, {"is_core": true, "team_id": 1, "is_spawn": true}, {"is_core": false, "team_id": 0, "is_spawn": true}]
	var maps: Array = [{"name": "old", "file": "maps/old.msav", "texture": "tex"}, {"name": "keep", "file": "maps/keep.msav", "texture": null}]
	var r: Dictionary = state.source_maps_save_map_embed_state({"name": "old"}, maps, 10, 20, false, false, tiles, "prev/old", true, "msav", "maps/new.msav", "", "")
	proof["other_disposed_removed"] = ["texture_dispose", "old"] in r.get("ops") and r.get("map_names") == ["keep", "old"] and r.get("map").get("file") == "maps/old.msav"
	proof["teams_dedupe_spawns"] = r.get("map").get("teams") == [1] and r.get("map").get("spawns") == 2
	proof["preview_submit_ops"] = ["assets_unload", "prev/old.msav"] in r.get("ops") and ["generate_preview"] in r.get("ops") and ["write_cache", "old"] in r.get("ops") and ["submit_write_png", "prev/old"] in r.get("ops")
	proof["add_sort_last"] = r.get("ops")[r.get("ops").size() - 2] == ["maps_add", "old"] and r.get("ops")[r.get("ops").size() - 1] == ["maps_sort"]
	var fresh: Dictionary = state.source_maps_save_map_embed_state({"name": "new"}, maps, 5, 5, true, true, tiles, "prev/new", false, "msav", "maps/new_1.msav", "", "")
	proof["find_file_new"] = ["find_file", "new"] in fresh.get("ops") and fresh.get("map").get("file") == "maps/new_1.msav"
	proof["headless_skips_preview"] = not (["generate_preview"] in fresh.get("ops")) and fresh.get("map").get("teams") == [] and fresh.get("map").get("spawns") == 0
	var noname: Dictionary = state.source_maps_save_map_embed_state({}, maps, 5, 5, true, false, [], "p", false, "msav", "f", "", "")
	proof["no_name_throws"] = noname.get("thrown") == true and noname.get("wrapped") == "IllegalArgumentException" and noname.get("cause") == "Can't save a map with no name. How did this happen?" and noname.get("ops") == []
	var wfail: Dictionary = state.source_maps_save_map_embed_state({"name": "old"}, maps, 5, 5, true, false, [], "p", false, "msav", "f", "write_map", "ioerr")
	proof["write_map_throw_wraps"] = wfail.get("thrown") == true and wfail.get("wrapped") == "RuntimeException" and wfail.get("cause") == "ioerr" and wfail.get("map_names") == ["keep"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsSaveMapEmbedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

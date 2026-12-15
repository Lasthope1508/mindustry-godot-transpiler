extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var maps: Array = [{"name": "a", "preview_exists": true, "preview_path": "prev/a", "read_cache_throws": false}, {"name": "b", "preview_exists": true, "preview_path": "prev/b", "read_cache_throws": true}, {"name": "c", "preview_exists": false, "preview_path": "prev/c", "read_cache_throws": false}]
	var r: Dictionary = state.source_maps_load_previews_state(maps, "msav")
	proof["exists_assets_load"] = r.get("ops")[0] == ["assets_load", "prev/a.msav", "Texture", "MapPreviewParameter", "a"]
	proof["ext_suffix"] = ["assets_load", "prev/b.msav", "Texture", "MapPreviewParameter", "b"] in r.get("ops")
	proof["read_cache_after_load"] = r.get("ops").find(["assets_load", "prev/a.msav", "Texture", "MapPreviewParameter", "a"]) < r.get("ops").find(["read_cache", "a"])
	proof["cache_throw_queues"] = ["print_stack_trace", "b"] in r.get("ops") and r.get("queued") == ["b", "c"]
	proof["missing_queues_only"] = r.get("ops")[r.get("ops").size() - 1] == ["queue_new_preview", "c"] and not (["assets_load", "prev/c.msav", "Texture", "MapPreviewParameter", "c"] in r.get("ops"))
	proof["loaded_callback_texture"] = r.get("loaded_callbacks") == ["a", "b"]
	proof["order_preserved"] = r.get("ops").find(["read_cache", "a"]) < r.get("ops").find(["read_cache", "b"])
	var empty: Dictionary = state.source_maps_load_previews_state([], "msav")
	proof["empty_no_ops"] = empty.get("ops") == [] and empty.get("queued") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsLoadPreviewsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

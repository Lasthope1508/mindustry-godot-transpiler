extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_map_preview_loader_load_async_state("mgr", "map.png", "map", "param", false, null, "mapobj")
	proof["map_preview_loader_load_async_ok_ops"] = ok.get("ops") == [["super_load_async", "mgr", "map.png", "map", "param"]]
	proof["map_preview_loader_load_async_ok_not_queued"] = ok.get("queued") == false
	var err: Dictionary = {"msg": "io"}
	var bad: Dictionary = state.source_map_preview_loader_load_async_state("mgr", "map.png", "map", "param", true, err, "mapobj")
	proof["map_preview_loader_load_async_throw_ops"] = bad.get("ops") == [["super_load_async", "mgr", "map.png", "map", "param"], ["log_err", err], ["queue_new_preview", "mapobj"]]
	proof["map_preview_loader_load_async_queued"] = bad.get("queued") == true
	proof["map_preview_loader_load_async_no_delete"] = bad.get("ops", []).size() == 3
	proof["map_preview_loader_load_async_queue_last"] = bad.get("ops", [[]]).back() == ["queue_new_preview", "mapobj"]
	var ok2: Dictionary = state.source_map_preview_loader_load_async_state(null, "a.png", "a", null, false, err, null)
	proof["map_preview_loader_load_async_error_ignored_on_success"] = ok2.get("ops", []).size() == 1 and ok2.get("queued") == false
	proof["map_preview_loader_load_async_sibling_not_file_name"] = ok.get("ops", [[null, null, null]])[0][3] == "map"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPreviewLoaderLoadAsyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

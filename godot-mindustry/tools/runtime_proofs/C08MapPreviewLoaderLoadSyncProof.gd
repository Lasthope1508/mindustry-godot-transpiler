extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var sup: Dictionary = {"tex": "super"}
	var fil: Dictionary = {"tex": "file"}
	var ok: Dictionary = state.source_map_preview_loader_load_sync_state("mgr", "map.png", "mapfile", "param", sup, false, null, fil, false, null)
	proof["map_preview_loader_load_sync_super"] = is_same(ok.get("texture"), sup) and ok.get("source") == "super"
	proof["map_preview_loader_load_sync_super_ops"] = ok.get("ops") == [["super_load_sync", "mgr", "map.png", "mapfile", "param"]]
	var e1: Dictionary = {"msg": "a"}
	var mid: Dictionary = state.source_map_preview_loader_load_sync_state("mgr", "map.png", "mapfile", "param", sup, true, e1, fil, false, null)
	proof["map_preview_loader_load_sync_file_fallback"] = is_same(mid.get("texture"), fil) and mid.get("source") == "file"
	proof["map_preview_loader_load_sync_file_ops"] = mid.get("ops") == [["super_load_sync", "mgr", "map.png", "mapfile", "param"], ["log_err", e1], ["new_texture_file", "mapfile"]]
	var e2: Dictionary = {"msg": "b"}
	var bad: Dictionary = state.source_map_preview_loader_load_sync_state("mgr", "map.png", "mapfile", "param", sup, true, e1, fil, true, e2)
	proof["map_preview_loader_load_sync_error_fallback"] = bad.get("texture") == {"path": "sprites/error.png"} and bad.get("source") == "error"
	proof["map_preview_loader_load_sync_error_ops"] = bad.get("ops", []).back() == ["new_texture", "sprites/error.png"] and bad.get("ops", []).size() == 5
	proof["map_preview_loader_load_sync_both_errors_logged"] = bad.get("ops", [])[1] == ["log_err", e1] and bad.get("ops", [])[3] == ["log_err", e2]
	var ok2: Dictionary = state.source_map_preview_loader_load_sync_state(null, "a.png", "f", null, sup, false, e1, fil, true, e2)
	proof["map_preview_loader_load_sync_throw_flags_ignored_on_success"] = ok2.get("source") == "super" and ok2.get("ops", []).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPreviewLoaderLoadSyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

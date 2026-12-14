extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tex: Dictionary = {"id": 1}
	var err: Dictionary = {"id": 2}
	var r: Dictionary = state.source_map_safe_texture_state(tex, err)
	proof["map_safe_texture_present_kept"] = is_same(r.get("texture"), tex)
	proof["map_safe_texture_present_no_ops"] = r.get("ops", [1]).is_empty()
	var fallback: Dictionary = state.source_map_safe_texture_state(null, err)
	proof["map_safe_texture_null_fallback"] = is_same(fallback.get("texture"), err)
	proof["map_safe_texture_path_pinned"] = fallback.get("ops") == [["assets_get", "sprites/error.png"]]
	proof["map_safe_texture_ops_single"] = fallback.get("ops", []).size() == 1
	var empty: Dictionary = {}
	proof["map_safe_texture_empty_dict_kept"] = is_same(state.source_map_safe_texture_state(empty, err).get("texture"), empty)
	proof["map_safe_texture_result_keys"] = r.has("texture") and r.has("ops")
	proof["map_safe_texture_error_not_used_when_present"] = not is_same(r.get("texture"), err)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapSafeTextureProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

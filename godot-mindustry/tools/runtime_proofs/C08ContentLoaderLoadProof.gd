extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_content_loader_load_state()
	proof["content_loader_load_ops"] = r.get("ops") == [["initialize", "load_icon"], ["initialize", "load"]]
	proof["content_loader_load_icon_first"] = r.get("ops", [])[0] == ["initialize", "load_icon"]
	proof["content_loader_load_load_second"] = r.get("ops", [])[1] == ["initialize", "load"]
	proof["content_loader_load_op_count"] = r.get("ops", []).size() == 2
	proof["content_loader_load_keys"] = r.keys() == ["ops"]
	proof["content_loader_load_repeatable"] = state.source_content_loader_load_state().get("ops") == r.get("ops")
	proof["content_loader_load_op_is_array"] = typeof(r.get("ops", [null])[0]) == TYPE_ARRAY
	proof["content_loader_load_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

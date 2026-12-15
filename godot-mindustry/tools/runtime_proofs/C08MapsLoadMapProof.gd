extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var created: Dictionary = {"name": "arena"}
	var base: Array = [{"name": "old"}]
	var ok: Dictionary = state.source_maps_load_map_state("arena.msav", true, created, base)
	proof["create_custom_flag"] = ok.get("ops")[0] == ["create_map", "arena.msav", true]
	proof["appended_last"] = ok.get("maps").size() == 2 and is_same(ok.get("maps")[1], created)
	proof["sort_after_add"] = ok.get("ops")[1] == ["maps_add"] and ok.get("ops")[2] == ["maps_sort"]
	proof["map_identity"] = is_same(ok.get("map"), created) and ok.get("thrown") == false
	var thr: Dictionary = state.source_maps_load_map_state("bad.msav", false, {"name": null}, base)
	proof["null_name_throws"] = thr.get("thrown") == true and thr.get("map") == null
	proof["message_verbatim"] = thr.get("error") == "Map name cannot be empty! File: bad.msav"
	proof["list_untouched_on_throw"] = thr.get("maps").size() == 1 and thr.get("ops").size() == 1
	proof["input_not_mutated"] = base.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsLoadMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

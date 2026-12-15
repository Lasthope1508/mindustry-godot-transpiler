extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var created: Dictionary = {"name": "zone"}
	var ok: Dictionary = state.source_maps_load_internal_map_state("zone", "msav", created, false, "")
	proof["path_built_in_gd"] = ok.get("file") == "maps/zone.msav"
	proof["tree_get_first"] = ok.get("ops")[0] == ["tree_get", "maps/zone.msav"]
	proof["create_not_custom"] = ok.get("ops")[1] == ["create_map", "maps/zone.msav", false]
	proof["ok_map_identity"] = is_same(ok.get("map"), created) and ok.get("thrown") == false
	var thr: Dictionary = state.source_maps_load_internal_map_state("bad", "msav", {}, true, "io boom")
	proof["throw_wrapped_runtime"] = thr.get("wrapped") == "RuntimeException" and thr.get("thrown") == true and thr.get("map") == null
	proof["throw_cause_kept"] = thr.get("cause") == "io boom"
	proof["never_added_to_list"] = ok.get("added_to_list") == false and thr.get("added_to_list") == false
	proof["independent_calls"] = state.source_maps_load_internal_map_state("a", "msav", created, false, "").get("file") == "maps/a.msav"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsLoadInternalMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

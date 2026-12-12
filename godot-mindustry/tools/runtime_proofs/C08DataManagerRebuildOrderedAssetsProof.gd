extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var types: Array = [{"embedded": false, "has_seq": true, "assets": ["a1", "a2"]}, {"embedded": true, "has_seq": true, "assets": ["b1"]}, {"embedded": false, "has_seq": false, "assets": []}, {"embedded": false, "has_seq": true, "assets": ["d1"]}]
	var r: Dictionary = state.source_data_manager_rebuild_ordered_assets_state(types)
	proof["type_order_flatten"] = r.get("ordered_assets") == ["a1", "a2", "b1", "d1"]
	proof["embedded_excluded_external"] = r.get("ordered_external_assets") == ["a1", "a2", "d1"]
	proof["null_seq_skipped"] = r.get("ordered_assets").size() == 4 and not r.get("ordered_assets").has("")
	var es: Dictionary = state.source_data_manager_rebuild_ordered_assets_state([{"embedded": false, "has_seq": true, "assets": []}, {"embedded": false, "has_seq": true, "assets": ["x"]}])
	proof["empty_seq_ok"] = es.get("ordered_assets") == ["x"] and es.get("ordered_external_assets") == ["x"]
	var ae: Dictionary = state.source_data_manager_rebuild_ordered_assets_state([{"embedded": true, "has_seq": true, "assets": ["e1", "e2"]}])
	proof["all_embedded"] = ae.get("ordered_assets") == ["e1", "e2"] and ae.get("ordered_external_assets") == []
	var ne: Dictionary = state.source_data_manager_rebuild_ordered_assets_state([{"embedded": false, "has_seq": true, "assets": ["n1"]}])
	proof["none_embedded"] = ne.get("ordered_assets") == ["n1"] and ne.get("ordered_external_assets") == ["n1"]
	var nt: Dictionary = state.source_data_manager_rebuild_ordered_assets_state([])
	proof["no_types"] = nt.get("ordered_assets") == [] and nt.get("ordered_external_assets") == []
	proof["input_not_mutated"] = types.size() == 4 and types[0].get("assets") == ["a1", "a2"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerRebuildOrderedAssetsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

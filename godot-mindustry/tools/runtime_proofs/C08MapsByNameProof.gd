extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.byName(String) (N2651):
	# maps/Maps.java:
	# public Map byName(String name){
	# return maps.find(m -> m.name().equals(name));

	var maps: Array = [{"name": "alpha"}, {"name": "beta"}]
	var result: Dictionary = state.source_maps_by_name_state("alpha", maps)
	proof["by_name_found"] = result.get("map") == {"name": "alpha"}
	proof["by_name_missing_is_null"] = state.source_maps_by_name_state("gamma", maps).get("map") == null
	proof["by_name_first_wins"] = state.source_maps_by_name_state("alpha", [{"name": "alpha", "tag": "1"}, {"name": "alpha", "tag": "2"}]).get("map") == {"name": "alpha", "tag": "1"}
	proof["by_name_empty_list_is_null"] = state.source_maps_by_name_state("alpha", []).get("map") == null
	proof["by_name_one_key_envelope"] = result.size() == 1 and result.has("map")
	proof["by_name_case_sensitive"] = state.source_maps_by_name_state("Alpha", maps).get("map") == null
	var again: Dictionary = state.source_maps_by_name_state("alpha", maps)
	proof["by_name_deterministic"] = again == result
	var third: Dictionary = state.source_maps_by_name_state("alpha", maps)
	proof["by_name_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsByNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

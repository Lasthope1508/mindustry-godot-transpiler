extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.ShuffleMode.valid(Gamemode, Map) (N2651):
	# maps/Maps.java:
	# private static boolean valid(Gamemode mode, Map map){
	# if(mode == Gamemode.pvp) return map.custom || pvp;

	var result: Dictionary = state.source_maps_shuffle_mode_valid_state("survival", false, "plain", ["map1"])
	proof["shuffle_valid_survival_pvp_map"] = state.source_maps_shuffle_mode_valid_state("survival", false, "map1", ["map1"]).get("valid") == false
	proof["shuffle_valid_survival_clean_map"] = result.get("valid") == true
	proof["shuffle_valid_pvp_custom_map"] = state.source_maps_shuffle_mode_valid_state("pvp", true, "plain", []).get("valid") == true
	proof["shuffle_valid_pvp_nonpvp_map"] = state.source_maps_shuffle_mode_valid_state("pvp", false, "plain", []).get("valid") == false
	proof["shuffle_valid_unknown_mode"] = state.source_maps_shuffle_mode_valid_state("other", false, "map1", ["map1"]).get("valid") == true
	proof["shuffle_valid_one_key_envelope"] = result.size() == 1 and result.has("valid")
	var again: Dictionary = state.source_maps_shuffle_mode_valid_state("survival", false, "plain", ["map1"])
	proof["shuffle_valid_deterministic"] = again == result
	var third: Dictionary = state.source_maps_shuffle_mode_valid_state("survival", false, "plain", ["map1"])
	proof["shuffle_valid_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsShuffleModeValidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

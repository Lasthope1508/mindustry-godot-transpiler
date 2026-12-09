extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Item.isOnPlanet(Planet) (N2651):
	# type/Item.java:
	# public boolean isOnPlanet(Planet planet){
	# return super.isOnPlanet(planet) && !hidden;

	var result: Dictionary = state.source_item_is_on_planet_state(true, false)
	proof["is_on_planet_true_when_visible"] = result.get("is_on_planet") == true
	proof["is_on_planet_false_when_hidden"] = state.source_item_is_on_planet_state(true, true).get("is_on_planet") == false
	proof["is_on_planet_false_when_super_false"] = state.source_item_is_on_planet_state(false, false).get("is_on_planet") == false
	proof["is_on_planet_false_when_both_bad"] = state.source_item_is_on_planet_state(false, true).get("is_on_planet") == false
	proof["is_on_planet_one_key_envelope"] = result.size() == 1 and result.has("is_on_planet")
	proof["is_on_planet_result_is_bool"] = typeof(result.get("is_on_planet")) == TYPE_BOOL
	var again: Dictionary = state.source_item_is_on_planet_state(true, false)
	proof["is_on_planet_deterministic"] = again == result
	var third: Dictionary = state.source_item_is_on_planet_state(true, false)
	proof["is_on_planet_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemIsOnPlanetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

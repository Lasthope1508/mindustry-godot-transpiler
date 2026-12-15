extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var icon: Dictionary = {"name": "lock"}
	proof["no_preset_no_numbered_null"] = state.source_planet_generator_get_locked_icon_state(false, false, icon).get("icon") == null
	proof["preset_present_lock"] = is_same(state.source_planet_generator_get_locked_icon_state(true, false, icon).get("icon"), icon)
	proof["numbered_allowed_lock"] = is_same(state.source_planet_generator_get_locked_icon_state(false, true, icon).get("icon"), icon)
	proof["both_true_lock"] = is_same(state.source_planet_generator_get_locked_icon_state(true, true, icon).get("icon"), icon)
	proof["lock_icon_identity"] = is_same(state.source_planet_generator_get_locked_icon_state(true, false, icon).get("icon"), icon)
	proof["null_is_null_not_string"] = typeof(state.source_planet_generator_get_locked_icon_state(false, false, icon).get("icon")) == TYPE_NIL
	proof["only_null_case"] = state.source_planet_generator_get_locked_icon_state(false, true, icon).get("icon") != null and state.source_planet_generator_get_locked_icon_state(true, false, icon).get("icon") != null
	proof["repeatable"] = state.source_planet_generator_get_locked_icon_state(false, false, icon).get("icon") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorGetLockedIconProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

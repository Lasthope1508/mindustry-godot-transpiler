extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.updateTotalRadius() (N2675):
	# core/src/mindustry/type/Planet.java:337-343
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.
	# Args: radius, children (Array of {orbit_radius, total_radius}).

	proof["planet_update_total_radius_no_children"] = state.source_planet_update_total_radius_state(2.0, []).get("total_radius") == 2.0
	proof["planet_update_total_radius_child_extends"] = state.source_planet_update_total_radius_state(2.0, [{"orbit_radius": 5.0, "total_radius": 1.0}]).get("total_radius") == 6.0
	proof["planet_update_total_radius_child_inside"] = state.source_planet_update_total_radius_state(2.0, [{"orbit_radius": 1.0, "total_radius": 0.5}]).get("total_radius") == 2.0
	proof["planet_update_total_radius_max_of_many"] = state.source_planet_update_total_radius_state(2.0, [{"orbit_radius": 3.0, "total_radius": 1.0}, {"orbit_radius": 7.0, "total_radius": 2.0}, {"orbit_radius": 4.0, "total_radius": 4.0}]).get("total_radius") == 9.0
	proof["planet_update_total_radius_equal_bound"] = state.source_planet_update_total_radius_state(6.0, [{"orbit_radius": 5.0, "total_radius": 1.0}]).get("total_radius") == 6.0
	proof["planet_update_total_radius_zero_radius"] = state.source_planet_update_total_radius_state(0.0, [{"orbit_radius": 2.0, "total_radius": 3.0}]).get("total_radius") == 5.0
	proof["planet_update_total_radius_fractional"] = absf(state.source_planet_update_total_radius_state(0.12, [{"orbit_radius": 0.5, "total_radius": 0.25}]).get("total_radius") - 0.75) < 0.000001
	proof["planet_update_total_radius_order_independent"] = state.source_planet_update_total_radius_state(2.0, [{"orbit_radius": 4.0, "total_radius": 4.0}, {"orbit_radius": 7.0, "total_radius": 2.0}, {"orbit_radius": 3.0, "total_radius": 1.0}]).get("total_radius") == 9.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetUpdateTotalRadiusProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

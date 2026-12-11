extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func sector(id: int, has_base: bool, is_attacked: bool, core_size: int, being_played: bool, any_core: bool) -> Dictionary:
	return {"id": id, "has_base": has_base, "is_attacked": is_attacked, "items": {}, "dst": 1.0, "dst2": 1.0, "best_core_type_size": core_size, "is_being_played": being_played, "any_default_team_core_size_ge_4": any_core}


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector) (N2710)
	var dest_numbered: Dictionary = {"id": 10, "planet": "serpulo", "preset_present": false, "require_unlock": false, "allow_launch_loadout": false, "near_ids": [1, 2]}
	var absent: Dictionary = {"present": false}
	var selected_near: Dictionary = {"present": true, "id": 2, "planet": "serpulo", "has_base": true, "is_attacked": false, "items": {}, "best_core_type_size": 4, "is_being_played": false, "any_default_team_core_size_ge_4": false}
	var sectors_both: Array = [sector(1, true, false, 4, false, false), sector(2, true, false, 4, false, false)]
	var r1: Dictionary = state.source_serpulo_planet_generator_find_launch_candidate_state(dest_numbered, selected_near, sectors_both, [])
	proof["serpulo_planet_generator_find_launch_candidate_selected_near_numbered"] = r1.get("has_launch_sector") == true and r1.get("launch_sector_id") == 2

	var selected_far: Dictionary = {"present": true, "id": 9, "planet": "serpulo", "has_base": true, "is_attacked": false, "items": {}, "best_core_type_size": 4, "is_being_played": false, "any_default_team_core_size_ge_4": false}
	var r2: Dictionary = state.source_serpulo_planet_generator_find_launch_candidate_state(dest_numbered, selected_far, sectors_both, [])
	proof["serpulo_planet_generator_find_launch_candidate_selected_not_near_falls_to_near_find"] = r2.get("launch_sector_id") == 1

	var sectors_first: Array = [sector(1, true, false, 3, false, false), sector(2, true, false, 5, false, false)]
	var r3: Dictionary = state.source_serpulo_planet_generator_find_launch_candidate_state(dest_numbered, absent, sectors_first, [])
	proof["serpulo_planet_generator_find_launch_candidate_near_find_first_numbered"] = r3.get("launch_sector_id") == 2

	var sectors_played: Array = [sector(1, true, false, 2, true, true), sector(2, true, false, 5, false, false)]
	var r4: Dictionary = state.source_serpulo_planet_generator_find_launch_candidate_state(dest_numbered, absent, sectors_played, [])
	proof["serpulo_planet_generator_find_launch_candidate_numbered_via_being_played_core"] = r4.get("launch_sector_id") == 1

	var sectors_bad: Array = [sector(1, true, true, 5, false, false), sector(2, false, false, 5, false, false)]
	var r5: Dictionary = state.source_serpulo_planet_generator_find_launch_candidate_state(dest_numbered, absent, sectors_bad, [])
	proof["serpulo_planet_generator_find_launch_candidate_attacked_baseless_not_numbered"] = r5.get("has_launch_sector") == false and r5.get("launch_sector_id") == -1

	var dest_locked: Dictionary = {"id": 10, "planet": "serpulo", "preset_present": true, "require_unlock": true, "allow_launch_loadout": false, "near_ids": [1, 2]}
	var loadout: Array = [{"item": "copper", "amount": 100, "on_planet": true}]
	var selected_loadout: Dictionary = {"present": true, "id": 9, "planet": "serpulo", "has_base": true, "is_attacked": false, "items": {"copper": 150}, "best_core_type_size": 1, "is_being_played": false, "any_default_team_core_size_ge_4": false}
	var r6: Dictionary = state.source_serpulo_planet_generator_find_launch_candidate_state(dest_locked, selected_loadout, sectors_both, loadout)
	proof["serpulo_planet_generator_find_launch_candidate_require_unlock_delegates_super_loadout"] = r6.get("launch_sector_id") == 9

	var dest_locked_loadout: Dictionary = {"id": 10, "planet": "serpulo", "preset_present": true, "require_unlock": true, "allow_launch_loadout": true, "near_ids": [1, 2]}
	var r7: Dictionary = state.source_serpulo_planet_generator_find_launch_candidate_state(dest_locked_loadout, absent, sectors_both, [])
	proof["serpulo_planet_generator_find_launch_candidate_require_unlock_delegates_super_near"] = r7.get("launch_sector_id") == 1

	var r8: Dictionary = state.source_serpulo_planet_generator_find_launch_candidate_state(dest_numbered, absent, [], [])
	proof["serpulo_planet_generator_find_launch_candidate_no_candidate_null"] = r8.get("has_launch_sector") == false and r8.get("launch_sector_id") == -1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorFindLaunchCandidateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

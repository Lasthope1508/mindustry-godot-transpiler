extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func sector(id: int, has_base: bool, is_attacked: bool, items: Dictionary, dst: float, dst2: float) -> Dictionary:
	return {"id": id, "has_base": has_base, "is_attacked": is_attacked, "items": items, "dst": dst, "dst2": dst2, "best_core_type_size": 1, "is_being_played": false, "any_default_team_core_size_ge_4": false}


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PlanetGenerator.findLaunchCandidate(Sector, Sector) (N2710)
	var dest_preset: Dictionary = {"id": 10, "planet": "serpulo", "preset_present": true, "require_unlock": false, "allow_launch_loadout": false, "near_ids": [1, 2]}
	var loadout: Array = [{"item": "copper", "amount": 100, "on_planet": true}, {"item": "lead", "amount": 50, "on_planet": true}]
	var selected_ok: Dictionary = {"present": true, "id": 7, "planet": "serpulo", "has_base": true, "is_attacked": false, "items": {"copper": 100, "lead": 60}}
	var r1: Dictionary = state.source_planet_generator_find_launch_candidate_state(dest_preset, selected_ok, [], loadout)
	proof["planet_generator_find_launch_candidate_selected_with_loadout"] = r1.get("has_launch_sector") == true and r1.get("launch_sector_id") == 7

	var loadout_off: Array = [{"item": "copper", "amount": 100, "on_planet": true}, {"item": "thorium", "amount": 999, "on_planet": false}]
	var r2: Dictionary = state.source_planet_generator_find_launch_candidate_state(dest_preset, selected_ok, [], loadout_off)
	proof["planet_generator_find_launch_candidate_loadout_off_planet_filtered"] = r2.get("launch_sector_id") == 7

	var loadout_dup: Array = [{"item": "copper", "amount": 60, "on_planet": true}, {"item": "copper", "amount": 60, "on_planet": true}]
	var selected_short: Dictionary = {"present": true, "id": 7, "planet": "serpulo", "has_base": true, "is_attacked": false, "items": {"copper": 100}}
	var sectors_dup: Array = [sector(3, true, false, {"copper": 120}, 5.0, 25.0)]
	var r3: Dictionary = state.source_planet_generator_find_launch_candidate_state(dest_preset, selected_short, sectors_dup, loadout_dup)
	proof["planet_generator_find_launch_candidate_loadout_duplicates_accumulate"] = r3.get("launch_sector_id") == 3

	var absent: Dictionary = {"present": false}
	var sectors_tie: Array = [sector(3, true, false, {"copper": 200, "lead": 200}, 5.0, 25.0), sector(4, true, false, {"copper": 200, "lead": 200}, 5.0, 25.0), sector(5, true, false, {"copper": 200, "lead": 200}, 9.0, 81.0)]
	var r4: Dictionary = state.source_planet_generator_find_launch_candidate_state(dest_preset, absent, sectors_tie, loadout)
	proof["planet_generator_find_launch_candidate_min_dst_tie_last_wins"] = r4.get("launch_sector_id") == 4

	var sectors_skip: Array = [sector(3, true, true, {"copper": 200, "lead": 200}, 1.0, 1.0), sector(4, false, false, {"copper": 200, "lead": 200}, 2.0, 4.0), sector(5, true, false, {"copper": 200}, 3.0, 9.0), sector(6, true, false, {"copper": 200, "lead": 200}, 8.0, 64.0)]
	var r5: Dictionary = state.source_planet_generator_find_launch_candidate_state(dest_preset, absent, sectors_skip, loadout)
	proof["planet_generator_find_launch_candidate_min_skips_attacked_baseless_insufficient"] = r5.get("launch_sector_id") == 6

	var dest_numbered: Dictionary = {"id": 10, "planet": "serpulo", "preset_present": false, "require_unlock": false, "allow_launch_loadout": false, "near_ids": [1, 2]}
	var selected_near: Dictionary = {"present": true, "id": 2, "planet": "serpulo", "has_base": true, "is_attacked": false, "items": {}}
	var sectors_near: Array = [sector(1, true, false, {}, 1.0, 1.0), sector(2, true, false, {}, 2.0, 4.0)]
	var r6: Dictionary = state.source_planet_generator_find_launch_candidate_state(dest_numbered, selected_near, sectors_near, [])
	proof["planet_generator_find_launch_candidate_near_selected_direct"] = r6.get("launch_sector_id") == 2

	var sectors_near_find: Array = [sector(1, true, true, {}, 1.0, 1.0), sector(2, true, false, {}, 2.0, 4.0)]
	var r7: Dictionary = state.source_planet_generator_find_launch_candidate_state(dest_numbered, absent, sectors_near_find, [])
	var r7b: Dictionary = state.source_planet_generator_find_launch_candidate_state(dest_numbered, absent, [sector(1, false, false, {}, 1.0, 1.0)], [])
	proof["planet_generator_find_launch_candidate_near_find_first_null_not_contained"] = r7.get("launch_sector_id") == 2 and r7b.get("has_launch_sector") == false and r7b.get("launch_sector_id") == -1

	var dest_preset_loadout: Dictionary = {"id": 10, "planet": "serpulo", "preset_present": true, "require_unlock": false, "allow_launch_loadout": true, "near_ids": [1]}
	var sectors_fallback: Array = [sector(1, false, false, {}, 1.0, 1.0), sector(3, true, false, {}, 9.0, 10.0), sector(4, true, false, {}, 3.0, 40.0)]
	var r8: Dictionary = state.source_planet_generator_find_launch_candidate_state(dest_preset_loadout, absent, sectors_fallback, [])
	proof["planet_generator_find_launch_candidate_preset_fallback_dst2_min"] = r8.get("launch_sector_id") == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorFindLaunchCandidateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_world_load_sector_params_state("sec", 5, "serpulo", true, 100, true, true, true, true, 4242, false, null)
	proof["lsp_preset_ops"] = r0.get("ops").has(["preset_generate"]) and r0.get("ops").has(["preset_rules_get"]) and not r0.get("ops").has(["post_generate"])
	var r1: Dictionary = state.source_world_load_sector_params_state("sec", 5, "serpulo", true, 100, false, true, false, false, null, false, null)
	proof["lsp_planet_ops_postgenerate"] = r1.get("ops").has(["planet_generate", "sec"]) and r1.get("ops").has(["post_generate"]) and r1.get("rules_sector_set") == true
	var r2: Dictionary = state.source_world_load_sector_params_state("sec", 7, "erekir", true, 100, false, false, true, true, 1, false, null)
	proof["lsp_no_generator_throws_exact"] = r2.get("throws") == true and r2.get("error") == "Sector 7 on planet erekir has no generator or preset defined. Provide a planet generator or preset map." and r2.get("rules_sector_set") == false
	proof["lsp_info_waves_gate"] = r0.get("info_waves") == true and r1.get("info_waves") == null
	proof["lsp_spawn_position_core"] = r0.get("spawn_position") == 4242 and r0.get("ops").has(["spawn_position_set", 4242])
	proof["lsp_no_core_no_spawn"] = r1.get("spawn_position") == null and not r1.get("ops").has(["spawn_position_set", null])
	var r3: Dictionary = state.source_world_load_sector_params_state("sec", 5, "serpulo", true, 100, true, false, true, true, 9, true, "genfail")
	proof["lsp_generator_throw_skips_rest"] = r3.get("throws") == true and r3.get("error") == "genfail" and r3.get("info_waves") == null and r3.get("spawn_position") == null
	proof["lsp_rules_reset_second_call"] = r0.get("ops").count(["set_sector_rules", true]) == 2 and r1.get("ops").count(["set_sector_rules", true]) == 2
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldLoadSectorParamsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

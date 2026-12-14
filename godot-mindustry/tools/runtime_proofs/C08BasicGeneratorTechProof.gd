extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	var result: Dictionary = state.source_basic_generator_tech_state()
	proof["basic_generator_tech_delegate_op"] = result.get("ops")[0][0] == "tech"
	proof["basic_generator_tech_floor1_dark_panel_3"] = result.get("ops")[0][1] == "dark-panel-3"
	proof["basic_generator_tech_floor2_dark_panel_4"] = result.get("ops")[0][2] == "dark-panel-4"
	proof["basic_generator_tech_wall_dark_metal"] = result.get("ops")[0][3] == "dark-metal"
	proof["basic_generator_tech_single_op"] = result.get("ops").size() == 1 and result.get("ops")[0].size() == 4
	var again: Dictionary = state.source_basic_generator_tech_state()
	proof["basic_generator_tech_fresh_ops"] = not is_same(result.get("ops"), again.get("ops"))
	proof["basic_generator_tech_repeat_same"] = result.get("ops") == again.get("ops")
	proof["basic_generator_tech_no_extra_ops"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorTechProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

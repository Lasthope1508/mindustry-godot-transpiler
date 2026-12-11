extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.registerObjective(Prov<? extends MapObjective>...) (N2706, core/src/mindustry/game/MapObjectives.java)
	var existing: Array = ["FlagObjective"]
	var r: Dictionary = state.source_map_objectives_register_objective_state(["ResearchObjective", "CoreItemObjective"], existing)
	proof["register_objective_appends_in_order"] = r.get("all_objective_types") == ["FlagObjective", "ResearchObjective", "CoreItemObjective"]
	proof["register_objective_derived_names"] = r.get("derived_names") == ["Research", "CoreItem"]
	proof["register_objective_class_tags"] = r.get("class_tags") == [["research", "ResearchObjective"], ["Research", "ResearchObjective"], ["coreItem", "CoreItemObjective"], ["CoreItem", "CoreItemObjective"]]
	proof["register_objective_camelize_first_lower"] = r.get("class_tags", [])[2][0] == "coreItem"
	proof["register_objective_empty_noop"] = state.source_map_objectives_register_objective_state([], existing).get("all_objective_types") == ["FlagObjective"]
	var twice: Dictionary = state.source_map_objectives_register_objective_state(["ObjectiveObjective"], [])
	proof["register_objective_replace_all"] = twice.get("derived_names") == [""] and twice.get("class_tags") == [["", "ObjectiveObjective"], ["", "ObjectiveObjective"]]
	proof["register_objective_input_untouched"] = existing == ["FlagObjective"]
	proof["register_objective_deterministic"] = state.source_map_objectives_register_objective_state(["ResearchObjective", "CoreItemObjective"], existing).get("class_tags") == r.get("class_tags")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesRegisterObjectiveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

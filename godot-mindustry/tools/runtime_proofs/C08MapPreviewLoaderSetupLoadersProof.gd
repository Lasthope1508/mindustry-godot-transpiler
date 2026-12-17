extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_map_preview_loader_setup_loaders_state(false)
	proof["setup_loaders_registered"] = r.get("registered") == true
	proof["setup_loaders_field_names"] = r.get("field_names") == ["mindustry.game.Rules", "fog", "rules", "schematicsAllowed", "staticFog"]
	proof["setup_loaders_events_order"] = r.get("ops")[2] == ["events_on", "WorldLoadEvent"] and r.get("ops")[3] == ["events_on", "ResetEvent"] and r.get("ops")[4] == ["events_run", "Trigger.update", "check"] and r.get("ops")[5] == ["events_run", "Trigger.update", "restore_check"]
	proof["setup_loaders_preview_loaded_init"] = r.get("preview_loaded") == [false, false, false]
	proof["setup_loaders_check_present"] = r.get("check_present") == true
	var t: Dictionary = state.source_map_preview_loader_setup_loaders_state(true)
	proof["setup_loaders_throw_prints"] = t.get("ops").has(["print_stack_trace"])
	proof["setup_loaders_throw_not_registered"] = t.get("registered") == false and t.get("check_present") == false
	proof["setup_loaders_keys"] = r.keys() == ["ops", "registered", "preview_loaded", "check_present", "field_names"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPreviewLoaderSetupLoadersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

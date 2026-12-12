extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var fin: Array = [{"item": "copper", "amount": 30}, {"item": "lead", "amount": 50}]
	var r: Dictionary = state.source_tech_node_reset_state(fin, "copper-wall")
	proof["reset_zeroes_all"] = r.get("finished_requirements") == [{"item": "copper", "amount": 0}, {"item": "lead", "amount": 0}] and r.get("throws") == false
	proof["reset_save_called"] = r.get("save_called") == true
	proof["reset_settings_keys"] = r.get("settings_keys") == ["req-copper-wall-copper", "req-copper-wall-lead"]
	var empty: Dictionary = state.source_tech_node_reset_state([], "x")
	proof["reset_empty_still_saves"] = empty.get("save_called") == true and empty.get("finished_requirements") == [] and empty.get("settings_keys") == []
	var nullr: Dictionary = state.source_tech_node_reset_state(null, "x")
	proof["reset_null_throws_no_save"] = nullr.get("throws") == true and nullr.get("save_called") == false
	proof["reset_input_untouched"] = fin == [{"item": "copper", "amount": 30}, {"item": "lead", "amount": 50}]
	proof["reset_negative_zeroed"] = state.source_tech_node_reset_state([{"item": "copper", "amount": -5}], "x").get("finished_requirements") == [{"item": "copper", "amount": 0}]
	proof["reset_items_preserved"] = state.source_tech_node_reset_state([{"item": "b", "amount": 1}, {"item": "a", "amount": 2}], "x").get("finished_requirements") == [{"item": "b", "amount": 0}, {"item": "a", "amount": 0}]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechNodeResetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

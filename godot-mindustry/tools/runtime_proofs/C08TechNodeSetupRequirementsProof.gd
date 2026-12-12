extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var req: Array = [{"item": "copper", "amount": 100}, {"item": "lead", "amount": 50}]
	var r: Dictionary = state.source_tech_node_setup_requirements_state(req, "copper-wall", true, [30, 50])
	proof["setup_requirements_finished_from_settings"] = r.get("finished_requirements") == [{"item": "copper", "amount": 30}, {"item": "lead", "amount": 50}] and r.get("throws") == false
	proof["setup_requirements_settings_absent_zero"] = state.source_tech_node_setup_requirements_state(req, "copper-wall", false, [30, 50]).get("finished_requirements") == [{"item": "copper", "amount": 0}, {"item": "lead", "amount": 0}]
	var out_req: Array = r.get("requirements")
	out_req[0]["amount"] = 999
	proof["setup_requirements_requirements_preserved"] = req == [{"item": "copper", "amount": 100}, {"item": "lead", "amount": 50}]
	proof["setup_requirements_settings_keys"] = r.get("settings_keys") == ["req-copper-wall-copper", "req-copper-wall-lead"]
	var empty: Dictionary = state.source_tech_node_setup_requirements_state([], "copper-wall", true, [])
	proof["setup_requirements_empty"] = empty.get("finished_requirements") == [] and empty.get("settings_keys") == [] and empty.get("throws") == false
	proof["setup_requirements_duplicate_items"] = state.source_tech_node_setup_requirements_state([{"item": "copper", "amount": 1}, {"item": "copper", "amount": 2}], "x", true, [1, 2]).get("finished_requirements") == [{"item": "copper", "amount": 1}, {"item": "copper", "amount": 2}]
	proof["setup_requirements_null_throws"] = state.source_tech_node_setup_requirements_state(null, "x", true, []).get("throws") == true
	proof["setup_requirements_order_preserved"] = state.source_tech_node_setup_requirements_state([{"item": "b", "amount": 1}, {"item": "a", "amount": 2}, {"item": "c", "amount": 3}], "x", true, [7, 8, 9]).get("finished_requirements") == [{"item": "b", "amount": 7}, {"item": "a", "amount": 8}, {"item": "c", "amount": 9}]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechNodeSetupRequirementsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.TechNode.save() (N2747, core/src/mindustry/content/TechTree.java)
	var reqs: Array = [{"item": "copper", "amount": 30}, {"item": "lead", "amount": 10}]
	var saved: Dictionary = state.source_tech_node_save_state("duo", reqs, [0, 10])
	proof["save_puts_changed"] = saved.get("settings_ops").size() == 1 and saved.get("settings_ops")[0].get("value") == 30
	proof["save_skips_equal"] = state.source_tech_node_save_state("duo", reqs, [30, 10]).get("settings_ops").is_empty()
	proof["save_key_shape"] = saved.get("settings_ops")[0].get("key") == "req-duo-copper"
	proof["save_empty_no_ops"] = state.source_tech_node_save_state("duo", [], []).get("settings_ops").is_empty()
	proof["save_zero_amount_puts"] = state.source_tech_node_save_state("duo", [{"item": "copper", "amount": 0}], [5]).get("settings_ops").size() == 1
	var dup: Dictionary = state.source_tech_node_save_state("duo", [{"item": "copper", "amount": 30}, {"item": "copper", "amount": 30}], [0, 0])
	proof["save_duplicate_reads_written"] = dup.get("settings_ops").size() == 1
	var ordered: Dictionary = state.source_tech_node_save_state("duo", reqs, [1, 2])
	proof["save_order_kept"] = ordered.get("settings_ops")[0].get("key") == "req-duo-copper" and ordered.get("settings_ops")[1].get("key") == "req-duo-lead"
	proof["save_op_shape"] = saved.get("settings_ops")[0].keys() == ["op", "key", "value"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechNodeSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

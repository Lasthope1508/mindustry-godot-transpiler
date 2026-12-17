extends Node

const state := preload("res://src/game/SourceObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var table := {"id": "table"}
	var built: Dictionary = state.source_objective_build_state(table)
	proof["objective_build_no_ops"] = built.get("ops", [1]).is_empty()
	proof["objective_build_table_identity"] = is_same(built.get("table"), table)
	var null_table: Dictionary = state.source_objective_build_state(null)
	proof["objective_build_null_table"] = null_table.get("table") == null and null_table.get("ops", [1]).is_empty()
	var again: Dictionary = state.source_objective_build_state(table)
	proof["objective_build_repeat_empty"] = again.get("ops", [1]).is_empty() and is_same(again.get("table"), table)
	proof["objective_build_no_mutation"] = table == {"id": "table"}
	var dict_table := {"rows": 3}
	var built_dict: Dictionary = state.source_objective_build_state(dict_table)
	proof["objective_build_dict_table"] = is_same(built_dict.get("table"), dict_table) and dict_table == {"rows": 3}
	proof["objective_build_keys"] = built.keys() == ["table", "ops"]
	proof["objective_build_default_only"] = built.get("ops", [1]).is_empty() and null_table.keys() == ["table", "ops"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ObjectiveBuildProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

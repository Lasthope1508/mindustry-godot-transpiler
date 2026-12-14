extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var mapping: Array = ["p0", "pa"]
	var r: Dictionary = state.source_save_version_read_entities_state(mapping)
	proof["mapping_first"] = r.get("ops")[0] == ["read_entity_mapping"]
	proof["team_blocks_second"] = r.get("ops")[1] == ["read_team_blocks"]
	proof["world_third"] = r.get("ops")[2][0] == "read_world_entities"
	proof["mapping_identity"] = is_same(r.get("mapping"), mapping) and is_same(r.get("ops")[2][1], mapping)
	proof["ops_size_three"] = r.get("ops").size() == 3
	proof["order_exact"] = r.get("ops")[0][0] == "read_entity_mapping" and r.get("ops")[1][0] == "read_team_blocks" and r.get("ops")[2][0] == "read_world_entities"
	proof["null_mapping"] = state.source_save_version_read_entities_state(null).get("mapping") == null
	proof["independent_calls"] = state.source_save_version_read_entities_state(mapping).get("ops").size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_save4_read_entities_state("", "")
	proof["team_blocks_first"] = r.get("ops")[0] == ["read_team_blocks"]
	proof["world_entities_second"] = r.get("ops")[1][0] == "read_world_entities"
	proof["id_map_passed"] = r.get("ops")[1][1] == "EntityMapping.idMap"
	var t: Dictionary = state.source_save4_read_entities_state("read_team_blocks", "IOException")
	proof["team_blocks_throw_stops"] = t.get("ops").size() == 1 and t.get("completed") == false and t.get("error") == "IOException"
	var w: Dictionary = state.source_save4_read_entities_state("read_world_entities", "IOException")
	proof["world_entities_throw"] = w.get("ops").size() == 2 and w.get("completed") == false
	proof["completed_true"] = r.get("completed") == true
	proof["error_empty_on_success"] = r.get("error") == ""
	proof["two_ops_only"] = r.get("ops").size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08Save4ReadEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

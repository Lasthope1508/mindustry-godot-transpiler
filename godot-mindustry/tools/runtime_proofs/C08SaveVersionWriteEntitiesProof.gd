extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_save_version_write_entities_state()
	proof["mapping_first"] = r.get("ops")[0] == ["write_entity_mapping"]
	proof["team_blocks_second"] = r.get("ops")[1] == ["write_team_blocks"]
	proof["world_third"] = r.get("ops")[2] == ["write_world_entities"]
	proof["ops_size_three"] = r.get("ops").size() == 3
	proof["order_exact"] = r.get("ops") == [["write_entity_mapping"], ["write_team_blocks"], ["write_world_entities"]]
	proof["independent_calls"] = state.source_save_version_write_entities_state().get("ops") == r.get("ops")
	proof["no_extra_ops"] = r.get("ops").size() == 3 and r.size() == 1
	proof["delegate_names"] = r.get("ops")[0][0] == "write_entity_mapping" and r.get("ops")[2][0] == "write_world_entities"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

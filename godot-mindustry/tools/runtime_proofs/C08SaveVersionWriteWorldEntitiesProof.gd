extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var entities: Array = [{"serialize": true, "class_id": 5, "id": 10}, {"serialize": false, "class_id": 6, "id": 11}, {"serialize": true, "class_id": 7, "id": 12}]
	var r: Dictionary = state.source_save_version_write_world_entities_state(entities)
	proof["count_serialize_only"] = r.get("ops")[0] == ["write_int", 2] and r.get("count") == 2
	proof["skip_non_serialize"] = not r.get("written_ids").has(11)
	proof["chunk_order"] = r.get("ops").size() == 3 and r.get("ops")[1][0] == "write_chunk" and r.get("ops")[2][0] == "write_chunk"
	proof["before_write_before_write"] = r.get("ops")[1][1][2] == ["before_write"] and r.get("ops")[1][1][3] == ["write"]
	proof["class_and_id"] = r.get("ops")[1][1][0] == ["b", 5] and r.get("ops")[1][1][1] == ["i", 10]
	proof["empty_zero"] = state.source_save_version_write_world_entities_state([]).get("ops") == [["write_int", 0]]
	proof["order_preserved"] = r.get("written_ids") == [10, 12]
	proof["written_ids"] = r.get("ops")[2][1][1] == ["i", 12]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteWorldEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

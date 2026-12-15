extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var entries: Array = [
		{"type_id": 3, "mapped": false, "length": 10, "id": 0, "entity": "ghost"},
		{"type_id": 1, "mapped": true, "length": 8, "id": 42, "entity": "alpha"},
		{"type_id": 2, "mapped": true, "length": 8, "id": 42, "entity": "beta"},
		{"type_id": 1, "mapped": true, "length": 8, "id": 7, "entity": "gamma"}]
	var r: Dictionary = state.source_save_version_read_world_entities_state(4, entries, [100])
	var ops: Array = r.get("ops")
	var added: Array = r.get("added")
	proof["amount_first"] = ops[0] == ["read_int", 4] and r.get("count") == 4
	proof["unmapped_skipped"] = ops[1] == ["read_chunk", [["ub", 3], ["skip", 9]]]
	proof["mapped_entity_added"] = added[0].get("id") == 42 and added[0].get("entity") == "alpha"
	proof["duplicate_warns_reassigns"] = r.get("reassigned") == 1 and str(ops).contains("warn_duplicate")
	proof["reassign_next_id"] = added[2].get("id") == 100 and added[2].get("entity") == "beta"
	proof["after_read_all_last"] = ops[ops.size() - 1] == ["after_read_all"]
	var neg: Dictionary = state.source_save_version_read_world_entities_state(-2, entries, [])
	proof["negative_amount_noop"] = neg.get("added").is_empty() and neg.get("ops") == [["read_int", -2], ["after_read_all"]]
	var chunk: Array = ops[2][1]
	proof["check_next_id_before_read"] = chunk.find(["check_next_id", 42]) < chunk.find(["entity_read"]) and chunk.find(["set_id", 42]) < chunk.find(["entity_read"])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadWorldEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var entries: Array = [
		{"type_id": 3, "length": 10, "mapped": true, "entity": "e0"},
		{"type_id": 5, "length": 7, "mapped": false, "entity": null},
		{"type_id": 300, "length": 0, "mapped": false, "entity": null},
	]
	var r: Dictionary = state.source_legacy_save_version2_read_world_entities_state(3, entries, "", "")
	proof["chunk_order_mapped"] = r.get("ops")[0] == ["read_int", 3] and r.get("ops")[1] == ["read_legacy_short_chunk", [["ub", 3], ["entity_get", 3], ["entity_read"], ["add"]]] and r.get("completed") == true
	proof["unmapped_skip_length_minus_one"] = r.get("ops")[2] == ["read_legacy_short_chunk", [["ub", 5], ["skip", 6]]]
	proof["no_id_no_after_read_all"] = r.get("ops")[1][1].size() == 4 and not str(r.get("ops")).contains("after_read_all") and not str(r.get("ops")).contains("check_next_id")
	var neg: Dictionary = state.source_legacy_save_version2_read_world_entities_state(-2, entries, "", "")
	proof["negative_amount_zero"] = neg.get("ops") == [["read_int", -2]] and neg.get("added").is_empty() and neg.get("completed") == true
	proof["ub_narrowing"] = r.get("ops")[3][1][0] == ["ub", 44]
	var t: Dictionary = state.source_legacy_save_version2_read_world_entities_state(3, entries, "entity_read_0", "IOException")
	proof["throw_entity_read_stops"] = t.get("completed") == false and t.get("added").is_empty() and t.get("error") == "IOException" and t.get("ops").size() == 2
	proof["skip_negative_length"] = r.get("ops")[3] == ["read_legacy_short_chunk", [["ub", 44], ["skip", -1]]]
	proof["added_collected"] = r.get("added") == ["e0"] and r.get("count") == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LegacySaveVersion2ReadWorldEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

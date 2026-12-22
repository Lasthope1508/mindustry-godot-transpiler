extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_short_chunk_save_version_read_world_entities_state(3, [
		{"type_id": 5, "mapped": true, "length": 9, "id": 42, "entity": "a"},
		{"type_id": 7, "mapped": false, "length": 4, "id": 0, "entity": null},
		{"type_id": 5, "mapped": true, "length": 9, "id": 42, "entity": "b"},
	], 256, "", "")
	proof["mapped_unmapped_duplicate_add_order"] = r.get("added") == [{"id": 42, "entity": "a"}, {"id": 42, "entity": "b"}] and r.get("count") == 3 and r.get("completed") == true and r.get("error") == "" and r.get("ops") == [["read_int", 3], ["read_legacy_short_chunk", [["ub", 5], ["i", 42], ["entity_get", 5], ["check_next_id", 42], ["set_id", 42], ["entity_read"], ["add"]]], ["read_legacy_short_chunk", [["ub", 7], ["skip", 3]]], ["read_legacy_short_chunk", [["ub", 5], ["i", 42], ["entity_get", 5], ["check_next_id", 42], ["set_id", 42], ["entity_read"], ["add"]]], ["after_read_all"]]
	var neg: Dictionary = state.source_short_chunk_save_version_read_world_entities_state(-2, [], 256, "", "")
	var zero: Dictionary = state.source_short_chunk_save_version_read_world_entities_state(0, [], 256, "", "")
	proof["negative_and_zero_amount_after_read_all"] = neg.get("added") == [] and neg.get("count") == -2 and neg.get("completed") == true and neg.get("ops") == [["read_int", -2], ["after_read_all"]] and zero.get("ops") == [["read_int", 0], ["after_read_all"]] and zero.get("completed") == true
	var oob: Dictionary = state.source_short_chunk_save_version_read_world_entities_state(2, [
		{"type_id": 5, "mapped": true, "length": 9, "id": 1, "entity": "a"},
		{"type_id": 200, "mapped": true, "length": 9, "id": 2, "entity": "b"},
	], 128, "", "")
	proof["type_id_out_of_bounds"] = oob.get("added") == [{"id": 1, "entity": "a"}] and oob.get("completed") == false and oob.get("error") == "ArrayIndexOutOfBoundsException: Index 200 out of bounds for length 128" and oob.get("ops")[-1] == ["read_legacy_short_chunk", [["ub", 200]]] and not str(oob.get("ops")).contains("after_read_all")
	var missing: Dictionary = state.source_short_chunk_save_version_read_world_entities_state(2, [
		{"type_id": 5, "mapped": true, "length": 9, "id": 1, "entity": "a"},
	], 256, "", "")
	proof["missing_entry_eof"] = missing.get("added") == [{"id": 1, "entity": "a"}] and missing.get("completed") == false and missing.get("error") == "EOFException" and missing.get("ops")[-1] == ["read_legacy_short_chunk"] and not str(missing.get("ops")).contains("after_read_all")
	var thrown: Dictionary = state.source_short_chunk_save_version_read_world_entities_state(1, [
		{"type_id": 5, "mapped": true, "length": 9, "id": 7, "entity": "a"},
	], 256, "entity_read_0", "IOException: boom")
	proof["entity_read_throw"] = thrown.get("added") == [] and thrown.get("completed") == false and thrown.get("error") == "IOException: boom" and thrown.get("ops")[-1] == ["read_legacy_short_chunk", [["ub", 5], ["i", 7], ["entity_get", 5], ["check_next_id", 7], ["set_id", 7], ["entity_read"]]] and not str(thrown.get("ops")).contains("after_read_all")
	var skips: Dictionary = state.source_short_chunk_save_version_read_world_entities_state(2, [
		{"type_id": 7, "mapped": false, "length": 0, "id": 0, "entity": null},
		{"type_id": 8, "mapped": false, "length": 1, "id": 0, "entity": null},
	], 256, "", "")
	proof["skip_length_minus_one"] = skips.get("added") == [] and skips.get("completed") == true and skips.get("ops") == [["read_int", 2], ["read_legacy_short_chunk", [["ub", 7], ["skip", -1]]], ["read_legacy_short_chunk", [["ub", 8], ["skip", 0]]], ["after_read_all"]]
	var wrap: Dictionary = state.source_short_chunk_save_version_read_world_entities_state(2, [
		{"type_id": 300, "mapped": false, "length": 65537, "id": 0, "entity": null},
		{"type_id": -1, "mapped": true, "length": 9, "id": -5, "entity": "z"},
	], 256, "", "")
	proof["ub_and_length_wrap"] = wrap.get("added") == [{"id": -5, "entity": "z"}] and wrap.get("completed") == true and wrap.get("ops")[1] == ["read_legacy_short_chunk", [["ub", 44], ["skip", 0]]] and wrap.get("ops")[2] == ["read_legacy_short_chunk", [["ub", 255], ["i", -5], ["entity_get", 255], ["check_next_id", -5], ["set_id", -5], ["entity_read"], ["add"]]]
	var extra: Dictionary = state.source_short_chunk_save_version_read_world_entities_state(1, [
		{"type_id": 5, "mapped": true, "length": 9, "id": 1, "entity": "a"},
		{"type_id": 5, "mapped": true, "length": 9, "id": 2, "entity": "b"},
	], 256, "", "")
	proof["extra_entries_ignored"] = extra.get("added") == [{"id": 1, "entity": "a"}] and extra.get("count") == 1 and extra.get("completed") == true and extra.get("ops").size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ShortChunkSaveVersionReadWorldEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

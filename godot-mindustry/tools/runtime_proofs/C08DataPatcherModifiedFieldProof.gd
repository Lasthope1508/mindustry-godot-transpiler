extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var meta: Dictionary = {"field_token": "health"}
	var r0: Dictionary = state.source_data_patcher_modified_field_state(true, "tgt", "health", 5, meta, false, false, false, "tgt")
	proof["modified_meta_registers_reset"] = r0.get("reset_registered") == true and r0.get("ops").size() == 2 and r0.get("ops")[1][1].get("kind") == "field_set"
	var r1: Dictionary = state.source_data_patcher_modified_field_state(true, "tgt", "health", 5, meta, true, false, false, "tgt")
	proof["modified_duplicate_record_skips"] = r1.get("reset_registered") == false and r1.get("ops").is_empty()
	var r2: Dictionary = state.source_data_patcher_modified_field_state(true, "seq", "2", "v", null, false, true, false, "seq")
	proof["modified_seq_index_reset"] = r2.get("ops")[0][1].get("kind") == "seq_set" and r2.get("ops")[0][1].get("index") == 2
	var r3: Dictionary = state.source_data_patcher_modified_field_state(true, "arr", "-1", "v", null, false, false, true, "arr")
	proof["modified_array_index_reset"] = r3.get("ops")[0][1].get("kind") == "array_set" and r3.get("ops")[0][1].get("index") == -1
	var r4: Dictionary = state.source_data_patcher_modified_field_state(true, "tgt", "nope", 5, null, false, false, false, "Thing@1")
	proof["modified_missing_field_warns"] = r4.get("warnings") == ["Missing field nope for object Thing@1"] and r4.get("ops").is_empty()
	var r5: Dictionary = state.source_data_patcher_modified_field_state(false, "tgt", "health", 5, meta, false, false, false, "tgt")
	proof["modified_not_applied_early"] = r5.get("ops").is_empty() and r5.get("warnings").is_empty()
	var r6: Dictionary = state.source_data_patcher_modified_field_state(true, null, "health", 5, meta, false, false, false, "null")
	proof["modified_null_target_early"] = r6.get("ops").is_empty() and r6.get("reset_registered") == false
	var r7: Dictionary = state.source_data_patcher_modified_field_state(true, "seq", "x", "v", null, false, true, false, "seq")
	proof["modified_bad_index_throws"] = r7.get("throws") == "NumberFormatException" and r7.get("ops").is_empty()
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherModifiedFieldProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

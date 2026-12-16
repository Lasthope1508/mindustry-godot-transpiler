extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_legacy_save_version_read_legacy_entities_state(2, [2, 1], "", "")
	proof["group_loop_order"] = r.get("ops") == [["read_byte", "groups", 2], ["read_int", "amount", 2], ["skip_legacy_short_chunk"], ["skip_legacy_short_chunk"], ["read_int", "amount", 1], ["skip_legacy_short_chunk"]] and r.get("completed") == true
	var neg: Dictionary = state.source_legacy_save_version_read_legacy_entities_state(-1, [5], "", "")
	proof["negative_groups_skip_all"] = neg.get("ops") == [["read_byte", "groups", -1]] and neg.get("skips") == 0 and neg.get("completed") == true
	var narrowed: Dictionary = state.source_legacy_save_version_read_legacy_entities_state(200, [5], "", "")
	proof["byte_narrowing_groups"] = narrowed.get("ops") == [["read_byte", "groups", -56]] and narrowed.get("completed") == true
	var neg_amount: Dictionary = state.source_legacy_save_version_read_legacy_entities_state(2, [-2, 1], "", "")
	proof["negative_amount_next_group"] = neg_amount.get("skips") == 1 and neg_amount.get("ops").size() == 4 and neg_amount.get("completed") == true
	var t: Dictionary = state.source_legacy_save_version_read_legacy_entities_state(2, [2, 1], "skip_0_1", "IOException")
	proof["throw_in_skip_stops"] = t.get("completed") == false and t.get("skips") == 1 and t.get("error") == "IOException"
	var at: Dictionary = state.source_legacy_save_version_read_legacy_entities_state(2, [2, 1], "amount_1", "IOException")
	proof["throw_at_amount"] = at.get("completed") == false and at.get("skips") == 2
	var zero: Dictionary = state.source_legacy_save_version_read_legacy_entities_state(0, [], "", "")
	proof["zero_groups_completed"] = zero.get("ops") == [["read_byte", "groups", 0]] and zero.get("completed") == true
	proof["skips_counted"] = r.get("skips") == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LegacySaveVersionReadLegacyEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

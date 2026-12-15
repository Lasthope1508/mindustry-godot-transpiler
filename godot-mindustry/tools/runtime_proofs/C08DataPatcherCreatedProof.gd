extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_data_patcher_created_state({"token": "w", "kind": "weapon", "name": "gun"}, false, [])
	proof["created_weapon_init_load"] = r0.get("ops") == [["init", "w"], ["load", "w"]]
	var r1: Dictionary = state.source_data_patcher_created_state({"token": "c", "kind": "content", "name": "item"}, false, [])
	proof["created_content_init_post_load"] = r1.get("ops") == [["init", "c"], ["post_init", "c"], ["load", "c"]]
	var stack: Array = [{"token": "owner", "kind": "content", "name": "turret", "is_mappable_content": true, "is_block": true}]
	var r2: Dictionary = state.source_data_patcher_created_state({"token": "part", "kind": "draw_part", "name": ""}, false, stack)
	proof["created_draw_part_parent_name"] = r2.get("ops") == [["load", "part", "turret"]] and r2.get("parent") == "owner"
	var r3: Dictionary = state.source_data_patcher_created_state({"token": "draw", "kind": "draw_block", "name": ""}, false, stack)
	proof["created_draw_block_parent_token"] = r3.get("ops") == [["load", "draw", "owner"]]
	var self_stack: Array = [{"token": "part", "kind": "content", "name": "self", "is_mappable_content": true, "is_block": false}, {"token": "owner", "kind": "content", "name": "turret", "is_mappable_content": true, "is_block": true}]
	var r4: Dictionary = state.source_data_patcher_created_state({"token": "part", "kind": "draw_part", "name": ""}, false, self_stack)
	proof["created_parent_skips_self"] = r4.get("parent") == "owner"
	var r5: Dictionary = state.source_data_patcher_created_state({"token": "w", "kind": "weapon", "name": "gun"}, true, stack)
	proof["created_headless_no_load"] = r5.get("ops") == [["init", "w"]] and r5.get("parent_search_evaluated") == false
	var r6: Dictionary = state.source_data_patcher_created_state({"token": "x", "kind": "other", "name": ""}, false, [])
	proof["created_other_no_ops"] = r6.get("ops").is_empty() and r6.get("parent") == null
	var last_stack: Array = [{"token": "first", "kind": "content", "name": "a", "is_mappable_content": true, "is_block": false}, {"token": "skip", "kind": "other", "name": "", "is_mappable_content": false, "is_block": false}, {"token": "last", "kind": "weapon", "name": "b", "is_mappable_content": false, "is_block": false}]
	var r7: Dictionary = state.source_data_patcher_created_state({"token": "part", "kind": "draw_part", "name": ""}, false, last_stack)
	proof["created_parent_last_match"] = r7.get("parent") == "last" and r7.get("ops") == [["load", "part", "b"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherCreatedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

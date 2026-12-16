extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_data_patcher_unapply_reload_state(false, true, [{"token": "a"}], ["v1"], [{"token": "c"}])
	proof["unapply_not_applied_noop"] = r0.get("ops") == [] and r0.get("applied") == false and r0.get("resetters").size() == 1 and r0.get("added_vars") == ["v1"]
	var r1: Dictionary = state.source_data_patcher_unapply_reload_state(true, true, [{"token": "a"}, {"token": "b"}], ["v1", "v2"], [{"token": "c"}])
	proof["unapply_ops_order"] = r1.get("ops").slice(0, 3) == [["call_content_remove"], ["set_content", "content_loader"], ["set_applied", false]] and r1.get("error") == null
	proof["unapply_resetters_reversed"] = ["reset", "b"] in r1.get("ops") and r1.get("ops").find(["reset", "b"]) < r1.get("ops").find(["reset", "a"])
	var r2: Dictionary = state.source_data_patcher_unapply_reload_state(true, false, [{"token": "a", "throws": true, "error": "boom"}, {"token": "b"}], [], [])
	proof["unapply_resetter_throw_logged_continues"] = ["log_err", "Failed to un-apply patch!", "boom"] in r2.get("ops") and ["reset", "b"] in r2.get("ops") and r2.get("error") == null
	proof["unapply_clears_state"] = r1.get("resetters") == [] and r1.get("added_vars") == [] and r1.get("after_callbacks") == [] and ["clear_usedpatches"] in r1.get("ops") and ["clear_added_content"] in r1.get("ops")
	proof["unapply_reload_flag"] = ["fix_content_arrays"] in r1.get("ops") and not (["fix_content_arrays"] in r2.get("ops"))
	var r3: Dictionary = state.source_data_patcher_unapply_reload_state(true, true, [], [], [{"token": "c1", "throws": true, "error": "cb"}, {"token": "c2"}])
	proof["unapply_after_callback_throw_stops"] = r3.get("error") == {"error": "cb"} and not (["clear_after_callbacks"] in r3.get("ops")) and not (["fix_content_arrays"] in r3.get("ops")) and r3.get("after_callbacks").size() == 2
	proof["unapply_logic_vars_removed"] = ["remove_logic_var", "v1"] in r1.get("ops") and ["remove_logic_var", "v2"] in r1.get("ops")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherUnapplyReloadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

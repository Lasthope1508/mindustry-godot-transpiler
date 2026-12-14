extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_preview_loader_load_async_state("mgr", "slot.png", "slot", "param", false, null)
	proof["save_preview_loader_load_async_ok_ops"] = ok.get("ops") == [["super_load_async", "mgr", "slot.png", "slot", "param"]]
	proof["save_preview_loader_load_async_ok_not_deleted"] = ok.get("deleted") == false
	var err: Dictionary = {"msg": "io"}
	var bad: Dictionary = state.source_save_preview_loader_load_async_state("mgr", "slot.png", "slot", "param", true, err)
	proof["save_preview_loader_load_async_throw_ops"] = bad.get("ops") == [["super_load_async", "mgr", "slot.png", "slot", "param"], ["print_stack_trace", err], ["delete", "slot"]]
	proof["save_preview_loader_load_async_deleted"] = bad.get("deleted") == true
	proof["save_preview_loader_load_async_super_first"] = bad.get("ops", [[]])[0][0] == "super_load_async"
	proof["save_preview_loader_load_async_delete_last"] = bad.get("ops", [[]]).back() == ["delete", "slot"]
	var ok2: Dictionary = state.source_save_preview_loader_load_async_state(null, "a.png", "a", null, false, err)
	proof["save_preview_loader_load_async_error_ignored_on_success"] = ok2.get("ops", []).size() == 1 and ok2.get("deleted") == false
	proof["save_preview_loader_load_async_sibling_not_file_name"] = ok.get("ops", [[null, null, null]])[0][3] == "slot"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavePreviewLoaderLoadAsyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

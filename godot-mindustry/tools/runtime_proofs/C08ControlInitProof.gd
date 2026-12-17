extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var off := state.source_control_init_state(false, 1.0)
	var on := state.source_control_init_state(true, 30.0)
	proof["rpc_always"] = off.get("ops")[0] == ["update_rpc"] and on.get("ops")[0] == ["update_rpc"]
	proof["no_dialog_when_unchanged"] = off.get("dialog_shown") == false and off.get("ops").size() == 1 and off.get("countdown_after") == null
	var outer: Array = on.get("ops")[1]
	var inner: Array = outer[1]
	var dialog_ops: Array = inner[1]
	proof["double_post_nesting"] = outer[0] == "post" and inner[0] == "post" and dialog_ops[0] == ["dialog_new", "@confirm"]
	proof["dialog_setup_order"] = dialog_ops[1] == ["dialog_fill_parent", true] and dialog_ops[2] == ["countdown", 660.0] and dialog_ops[-1] == ["dialog_show"] and on.get("dialog_shown") == true
	proof["countdown_label"] = on.get("countdown_after") == 630.0 and on.get("label_seconds") == 10 and dialog_ops.has(["label", "uiscale.reset", 10, 10.0])
	var expired := state.source_control_init_state(true, 660.0)
	var expired_ops: Array = expired.get("ops")[1][1][1]
	proof["countdown_expiry_exit"] = expired.get("countdown_after") == 0.0 and expired_ops.has(["exit_run"]) and expired.get("label_seconds") == 0
	proof["cancel_button_exit"] = dialog_ops.has(["button", "@uiscale.cancel", "exit"]) and on.get("exit_ops") == [["settings_put", "uiscale", 100], ["settings_put", "uiscalechanged", false], ["dialog_hide"], ["app_exit"]]
	proof["ok_button"] = dialog_ops.has(["button", "@ok", "ok"]) and on.get("ok_ops") == [["settings_put", "uiscalechanged", false], ["dialog_hide"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var schematic: Dictionary = {"name": "demo"}
	var error_texture: Dictionary = {"kind": "error"}
	var buffer_texture: Dictionary = {"kind": "buffer"}
	var guarded: Dictionary = state.source_schematics_get_preview_state(schematic, [], true, buffer_texture, false, "demo", "demo.msch", error_texture)
	proof["get_preview_errored_guard"] = is_same(guarded.get("texture"), error_texture)
	proof["get_preview_errored_no_ops"] = guarded.get("ops", [1]).is_empty()
	var ok: Dictionary = state.source_schematics_get_preview_state(schematic, [], false, buffer_texture, false, "demo", "demo.msch", error_texture)
	proof["get_preview_buffer_texture"] = is_same(ok.get("texture"), buffer_texture) and ok.get("ops", [1]).is_empty()
	var errored: Array = []
	var failed: Dictionary = state.source_schematics_get_preview_state(schematic, errored, false, buffer_texture, true, "demo", "demo.msch", error_texture)
	proof["get_preview_throw_error_texture"] = is_same(failed.get("texture"), error_texture)
	proof["get_preview_throw_log_message"] = failed.get("ops", [])[0].get("message") == "Failed to get preview for schematic 'demo' (demo.msch)"
	proof["get_preview_throw_errored_add_identity"] = errored.size() == 1 and is_same(errored[0], schematic) and is_same(failed.get("errored"), errored)
	var op_names: Array = []
	for op in failed.get("ops", []):
		op_names.append(op.get("op"))
	proof["get_preview_throw_ops_order"] = op_names == ["log_err", "log_err_throwable", "errored_add"]
	var null_file: Dictionary = state.source_schematics_get_preview_state(schematic, [], false, buffer_texture, true, "demo", null, error_texture)
	proof["get_preview_null_file_message"] = null_file.get("ops", [])[0].get("message") == "Failed to get preview for schematic 'demo' (null)"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsGetPreviewProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

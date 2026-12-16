extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var handler: Dictionary = {"commands": ["help"], "prefix": "/"}
	var r: Dictionary = state.source_mod_register_server_commands_state(handler)
	proof["ms_ops_empty"] = r.get("ops") == []
	proof["ms_handler_identity"] = is_same(r.get("handler"), handler)
	proof["ms_handler_untouched"] = handler.size() == 2 and handler.get("commands") == ["help"]
	proof["ms_null_handler_ok"] = state.source_mod_register_server_commands_state(null).get("handler") == null
	proof["ms_repeat_empty"] = state.source_mod_register_server_commands_state(handler).get("ops") == []
	proof["ms_no_error_key"] = not r.has("error")
	proof["ms_result_two_keys"] = r.size() == 2
	proof["ms_ops_is_array"] = r.get("ops") is Array
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModRegisterServerCommandsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

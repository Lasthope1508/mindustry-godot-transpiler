extends Node

const state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var mod: Dictionary = {"name": "mymod"}
	var file: Dictionary = {"name": "main.js", "read_string": "print(1)"}
	var result: Dictionary = state.source_scripts_run_mod_file_state(mod, file, false)
	proof["scripts_run_mod_file_set_first"] = result.get("ops")[0][0] == "set_current_mod"
	proof["scripts_run_mod_file_delegate_label"] = result.get("ops")[1][2] == "mymod/main.js"
	proof["scripts_run_mod_file_delegate_wrap_true"] = result.get("ops")[1][3] == true
	proof["scripts_run_mod_file_delegate_script_text"] = result.get("ops")[1][1] == "print(1)"
	proof["scripts_run_mod_file_clears_after"] = result.get("ops")[2][0] == "set_current_mod" and result.get("ops")[2][1] == null
	proof["scripts_run_mod_file_current_null_after"] = result.get("current_mod_after") == null
	var thrown: Dictionary = state.source_scripts_run_mod_file_state(mod, file, true)
	proof["scripts_run_mod_file_read_throw_keeps_mod"] = is_same(thrown.get("current_mod_after"), mod) and thrown.get("ops").size() == 1
	proof["scripts_run_mod_file_mod_identity"] = is_same(result.get("ops")[0][1], mod)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsRunModFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

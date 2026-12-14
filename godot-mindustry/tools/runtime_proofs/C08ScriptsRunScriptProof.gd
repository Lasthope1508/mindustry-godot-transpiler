extends Node

const state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var mod: Dictionary = {"name": "mymod"}
	var result: Dictionary = state.source_scripts_run_script_state("print(1)", "mymod/main.js", true, mod, "", "", null)
	proof["scripts_run_script_init_first"] = result.get("ops")[0][2] == "initscript.js" and result.get("ops")[0][3] == 1
	proof["scripts_run_script_init_text"] = result.get("ops")[0][1] == "modName = \"mymod\"\nscriptName = \"mymod/main.js\""
	proof["scripts_run_script_wrapped_text"] = result.get("ops")[1][1] == "(function(){'use strict';\nprint(1)\n})();" and result.get("ops")[1][3] == 0
	var unwrapped: Dictionary = state.source_scripts_run_script_state("print(1)", "global.js", false, null, "", "", null)
	proof["scripts_run_script_unwrapped_text"] = unwrapped.get("ops")[0][1] == "print(1)"
	proof["scripts_run_script_no_mod_no_init"] = unwrapped.get("ops").size() == 1
	proof["scripts_run_script_success_true"] = result.get("result") == true
	var thrown: Dictionary = state.source_scripts_run_script_state("bad(", "mymod/main.js", true, mod, "script", "EcmaError", "syntax")
	proof["scripts_run_script_throw_false_and_log"] = thrown.get("result") == false and thrown.get("ops")[2][0] == "log" and thrown.get("ops")[2][1] == "err" and thrown.get("ops")[2][3] == "EcmaError: syntax"
	var init_thrown: Dictionary = state.source_scripts_run_script_state("print(1)", "mymod/main.js", true, mod, "init", "EcmaError", null)
	proof["scripts_run_script_init_throw_skips_script"] = init_thrown.get("result") == false and init_thrown.get("ops").size() == 2 and init_thrown.get("ops")[1][3] == "EcmaError"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsRunScriptProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

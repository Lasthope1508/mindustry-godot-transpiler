extends Node

const state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_scripts_run_console_state("null", {"kind": "null"}, null)
	var r0b: Dictionary = state.source_scripts_run_console_state("undefined", {"kind": "undefined"}, null)
	proof["console_null_undefined"] = r0.get("result") == "null" and r0b.get("result") == "undefined" and r0.get("ops") == [["evaluate_string", "null", "console.js", 1]]
	var r1: Dictionary = state.source_scripts_run_console_state("[1,'a',null]", {"kind": "object_array", "elements": [1, "a", null]}, null)
	proof["console_object_array_tostring"] = r1.get("result") == "[1, a, null]"
	var r2: Dictionary = state.source_scripts_run_console_state("x", {"kind": "int_array", "elements": [1, -2, 3]}, null)
	proof["console_int_array_tostring"] = r2.get("result") == "[1, -2, 3]"
	var r3: Dictionary = state.source_scripts_run_console_state("x", {"kind": "float_array", "elements": ["1.0", "NaN", "Infinity"]}, null)
	proof["console_float_array_tostring"] = r3.get("result") == "[1.0, NaN, Infinity]"
	var r4: Dictionary = state.source_scripts_run_console_state("[true,'c']", {"kind": "native_array", "elements": [true, "c", null]}, null)
	proof["console_native_array_tostring"] = r4.get("result") == "[true, c, null]"
	var r5: Dictionary = state.source_scripts_run_console_state("x", {"kind": "java_object", "unwrapped": {"kind": "int_array", "elements": [7]}}, null)
	proof["console_java_object_unwrap"] = r5.get("result") == "[7]"
	var r6: Dictionary = state.source_scripts_run_console_state("throw 1", {"kind": "null"}, {"class_name": "EcmaError", "message": "boom"})
	var r6b: Dictionary = state.source_scripts_run_console_state("throw 1", {"kind": "null"}, {"class_name": "EcmaError", "message": null})
	proof["console_throw_error_format"] = r6.get("result") == "EcmaError: boom" and r6b.get("result") == "EcmaError"
	var r7: Dictionary = state.source_scripts_run_console_state("x", {"kind": "other", "to_string": null}, null)
	proof["console_tostring_null"] = r7.get("result") == "null"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsRunConsoleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

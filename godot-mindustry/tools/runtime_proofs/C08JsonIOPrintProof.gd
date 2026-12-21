extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_print_state("{a:1}", "{\n  a: 1\n}")
	proof["pretty_print_op"] = r.get("ops") == [["pretty_print", "{a:1}"]]
	proof["result_pretty"] = r.get("result") == "{\n  a: 1\n}" and r.get("completed") == true
	var e: Dictionary = state.source_json_io_print_state("", "")
	proof["empty_text"] = e.get("result") == "" and e.get("ops") == [["pretty_print", ""]]
	var n: Dictionary = state.source_json_io_print_state(null, null)
	proof["null_passthrough_descriptor"] = n.get("result") == null and n.get("ops")[0][1] == null
	proof["input_unchanged_op"] = r.get("ops")[0][1] == "{a:1}"
	var arr: Dictionary = state.source_json_io_print_state("[1,2]", "[\n  1,\n  2\n]")
	proof["array_pretty"] = arr.get("result") == "[\n  1,\n  2\n]"
	proof["single_leg"] = r.get("ops").size() == 1
	proof["completed_true"] = arr.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOPrintProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

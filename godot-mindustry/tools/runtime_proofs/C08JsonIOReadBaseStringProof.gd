extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_read_base_string_state("Rules", {"a": 0}, "{class:io.anuke.Rules}", {"a": 1})
	proof["json_base_leg"] = r.get("ops") == [["from_base_json", "jsonBase", "Rules", {"a": 0}, "{class:Rules}"]]
	proof["strip_prefix"] = r.get("stripped") == "{class:Rules}"
	proof["result_passthrough"] = r.get("result") == {"a": 1} and r.get("completed") == true
	var nb: Dictionary = state.source_json_io_read_base_string_state("Rules", null, "{a:1}", {"a": 1})
	proof["null_base_allowed"] = nb.get("completed") == true and nb.get("ops")[0][3] == null
	var n: Dictionary = state.source_json_io_read_base_string_state("Rules", {"a": 0}, null, null)
	proof["null_text_throws"] = n.get("completed") == false and n.get("error") == "NullPointerException" and n.get("ops") == []
	proof["base_in_op"] = r.get("ops")[0][3] == {"a": 0}
	proof["strip_all"] = state.source_json_io_read_base_string_state("Rules", null, "io.anuke.A io.anuke.B", null).get("stripped") == "A B"
	proof["error_empty"] = r.get("error") == ""
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOReadBaseStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_read_string_state("Rules", "{class:io.anuke.Rules}", {"a": 1})
	proof["strip_prefix"] = r.get("stripped") == "{class:Rules}"
	proof["from_json_op"] = r.get("ops") == [["from_json", "Rules", "{class:Rules}"]]
	proof["result_passthrough"] = r.get("result") == {"a": 1} and r.get("completed") == true
	var multi: Dictionary = state.source_json_io_read_string_state("Rules", "io.anuke.A io.anuke.B", null)
	proof["strip_all_occurrences"] = multi.get("stripped") == "A B"
	var plain: Dictionary = state.source_json_io_read_string_state("Rules", "{a:1}", {"a": 1})
	proof["plain_text_unchanged"] = plain.get("stripped") == "{a:1}"
	var n: Dictionary = state.source_json_io_read_string_state("Rules", null, null)
	proof["null_text_throws"] = n.get("completed") == false and n.get("error") == "NullPointerException" and n.get("ops") == []
	proof["null_stripped"] = n.get("stripped") == null and n.get("result") == null
	proof["partial_prefix_kept"] = state.source_json_io_read_string_state("Rules", "io.anuke", null).get("stripped") == "io.anuke"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOReadStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_custom_json_from_json_state("Rules", "{a:1}", {"a": 1})
	proof["delegate_null_base"] = r.get("ops") == [["from_base_json", "Rules", null, "{a:1}"]]
	proof["base_null"] = r.get("base") == null
	proof["result_passthrough"] = r.get("result") == {"a": 1} and r.get("completed") == true
	var legacy: Dictionary = state.source_json_io_custom_json_from_json_state("Rules", "{class:io.anuke.Rules}", {"a": 1})
	proof["text_not_stripped"] = legacy.get("ops")[0][3] == "{class:io.anuke.Rules}"
	var n: Dictionary = state.source_json_io_custom_json_from_json_state("Rules", null, null)
	proof["null_text_descriptor"] = n.get("ops")[0][3] == null and n.get("result") == null
	proof["single_leg"] = r.get("ops").size() == 1
	proof["type_passthrough"] = legacy.get("ops")[0][1] == "Rules"
	var s: Dictionary = state.source_json_io_custom_json_from_json_state("Seq", "[1]", [1])
	proof["seq_result"] = s.get("result") == [1]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOCustomJsonFromJsonProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_custom_json_from_base_json_state("Rules", {"a": 0}, "{a:1}", {"a": 1})
	proof["set_base_first"] = r.get("ops")[0] == ["set_base_object", {"a": 0}]
	proof["parse_second"] = r.get("ops")[1] == ["parse", "JsonReader", "{a:1}"]
	proof["read_value_null_element"] = r.get("ops")[2] == ["read_value", "Rules", null]
	proof["base_object_left_set"] = r.get("base_object") == {"a": 0}
	proof["result_passthrough"] = r.get("result") == {"a": 1} and r.get("completed") == true
	var nb: Dictionary = state.source_json_io_custom_json_from_base_json_state("Rules", null, "{a:1}", {"a": 1})
	proof["null_base_stored"] = nb.get("base_object") == null and nb.get("ops")[0] == ["set_base_object", null]
	var legacy: Dictionary = state.source_json_io_custom_json_from_base_json_state("Rules", null, "{class:io.anuke.Rules}", {"a": 1})
	proof["text_not_stripped"] = legacy.get("ops")[1][2] == "{class:io.anuke.Rules}"
	proof["three_legs"] = r.get("ops").size() == 3
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOCustomJsonFromBaseJsonProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var en: Dictionary = {"hello": "Hello"}
	var vi: Dictionary = {"hello": "Xin chao"}
	var r: Dictionary = state.source_map_locales_write_state([{"key": "en", "value": en}, {"key": "vi", "value": vi}])
	proof["map_locales_write_entry_order"] = r.get("ops")[0].get("key") == "en" and r.get("ops")[1].get("key") == "vi"
	proof["map_locales_write_value_identity"] = is_same(r.get("ops")[0].get("value"), en) and is_same(r.get("ops")[1].get("value"), vi)
	proof["map_locales_write_types"] = r.get("ops")[0].get("op") == "write_value" and r.get("ops")[0].get("type") == "StringMap" and r.get("ops")[0].get("element_type") == "String"
	var r0: Dictionary = state.source_map_locales_write_state([])
	proof["map_locales_write_empty"] = r0.get("ops") == [] and r0.get("count") == 0
	proof["map_locales_write_count"] = r.get("count") == 2
	var r1: Dictionary = state.source_map_locales_write_state([{"key": "en", "value": en}])
	proof["map_locales_write_single"] = r1.get("count") == 1 and r1.get("ops").size() == 1
	proof["map_locales_write_key_kept"] = r1.get("ops")[0].get("key") == "en"
	proof["map_locales_write_input_unchanged"] = en == {"hello": "Hello"} and vi == {"hello": "Xin chao"}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapLocalesWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

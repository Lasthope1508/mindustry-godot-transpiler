extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var result: Array = [{"kind": "ore"}]
	var legacy: Dictionary = state.source_map_filters_state({"build": 82}, result)
	proof["legacy_empty"] = legacy.get("legacy_empty") == true and legacy.get("filters") == [] and legacy.get("ops") == []
	proof["build_83_reads"] = state.source_map_filters_state({"build": 83}, result).get("legacy_empty") == false
	proof["build_missing_reads"] = state.source_map_filters_state({}, result).get("legacy_empty") == false
	proof["genfilters_present_reads"] = state.source_map_filters_state({"build": 10, "genfilters": "[x]"}, result).get("legacy_empty") == false
	proof["result_identity"] = is_same(state.source_map_filters_state({"build": 83}, result).get("filters"), result)
	proof["ops_genfilters"] = state.source_map_filters_state({"genfilters": "[y]"}, result).get("ops") == [["read_filters", "[y]"]]
	proof["build_82_with_genfilters"] = state.source_map_filters_state({"build": 82, "genfilters": "[]"}, result).get("ops") == [["read_filters", "[]"]]
	var tags: Dictionary = {"build": 82}
	state.source_map_filters_state(tags, result)
	proof["tags_not_mutated"] = tags.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapFiltersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

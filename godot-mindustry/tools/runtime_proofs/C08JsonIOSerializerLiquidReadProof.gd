extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_liquid_read_state("oil", {"name": "oil"}, {"name": "water"}, "Liquid")
	proof["happy_result"] = r.get("result") == {"name": "oil"}
	proof["happy_ops_order"] = r.get("ops") == [["as_string"], ["as_string"], ["get_by_name", "liquid", "oil"]]
	var n: Dictionary = state.source_json_io_serializer_liquid_read_state(null, {"name": "oil"}, {"name": "water"}, "Liquid")
	proof["null_returns_water"] = n.get("result") == {"name": "water"}
	proof["null_no_lookup"] = n.get("lookup_evaluated") == false and n.get("as_string_calls") == 1
	var m: Dictionary = state.source_json_io_serializer_liquid_read_state("nope", null, {"name": "water"}, "Liquid")
	proof["miss_returns_water"] = m.get("result") == {"name": "water"}
	proof["miss_lookup_evaluated"] = m.get("lookup_evaluated") == true
	proof["as_string_called_twice"] = r.get("as_string_calls") == 2 and m.get("as_string_calls") == 2
	proof["completed_true"] = r.get("completed") == true and n.get("completed") == true and m.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerLiquidReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

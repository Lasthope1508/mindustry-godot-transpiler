extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_planet_read_state("erekir", {"name": "erekir"}, {"name": "serpulo"}, "Planet")
	proof["happy_result"] = r.get("result") == {"name": "erekir"}
	proof["happy_ops_order"] = r.get("ops") == [["as_string"], ["as_string"], ["get_by_name", "planet", "erekir"]]
	var n: Dictionary = state.source_json_io_serializer_planet_read_state(null, {"name": "erekir"}, {"name": "serpulo"}, "Planet")
	proof["null_returns_null"] = n.get("result") == null
	proof["null_no_lookup"] = n.get("lookup_evaluated") == false and n.get("as_string_calls") == 1
	var m: Dictionary = state.source_json_io_serializer_planet_read_state("nope", null, {"name": "serpulo"}, "Planet")
	proof["miss_returns_serpulo"] = m.get("result") == {"name": "serpulo"}
	proof["miss_lookup_evaluated"] = m.get("lookup_evaluated") == true
	proof["as_string_called_twice"] = r.get("as_string_calls") == 2 and m.get("as_string_calls") == 2
	proof["completed_true"] = r.get("completed") == true and n.get("completed") == true and m.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerPlanetReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

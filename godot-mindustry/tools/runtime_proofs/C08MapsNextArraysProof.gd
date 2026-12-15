extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a: Dictionary = {"name": "a", "custom": false, "file_name": "a"}
	var b: Dictionary = {"name": "b", "custom": false, "file_name": "b"}
	var c: Dictionary = {"name": "c", "custom": true, "file_name": "c"}
	var ok: Dictionary = state.source_maps_next_arrays_state("survival", a, [[a, b], [c]], [a, b, c], [])
	proof["flatten_order"] = ok.get("flattened") == ["a", "b", "c"] and ok.get("size") == 3
	proof["prev_skipped"] = is_same(ok.get("next"), b)
	proof["first_valid_wins"] = ok.get("visited") == ["a", "b"]
	var pvp: Dictionary = {"name": "p", "custom": false, "file_name": "pvpmap"}
	var ok2: Dictionary = state.source_maps_next_arrays_state("survival", null, [[pvp, c]], [pvp, c], ["pvpmap"])
	proof["visited_order"] = ok2.get("visited") == ["p", "c"]
	proof["pvp_filtered_survival"] = is_same(ok2.get("next"), c)
	var solo: Dictionary = state.source_maps_next_arrays_state("survival", a, [[a]], [a], [])
	proof["size_one_prev_ok"] = is_same(solo.get("next"), a)
	var none: Dictionary = state.source_maps_next_arrays_state("survival", a, [[a, pvp]], [a, pvp], ["pvpmap"])
	proof["none_returns_null"] = none.get("next") == null and none.get("visited") == ["a", "p"]
	proof["independent_calls"] = state.source_maps_next_arrays_state("pvp", null, [[pvp]], [pvp], ["pvpmap"]).get("next") == pvp

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsNextArraysProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

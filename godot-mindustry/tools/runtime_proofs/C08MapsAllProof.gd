extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.all() (N2671):
	# core/src/mindustry/maps/Maps.java
	# Frame inputs are precomputed (see the register script).

	var maps: Array = [
		{"name": "a", "custom": true, "mod": null},
		{"name": "b", "custom": false, "mod": null},
		{"name": "c", "custom": false, "mod": "mod-c"},
	]
	var result: Dictionary = state.source_maps_all_state(maps)
	var again: Dictionary = state.source_maps_all_state(maps)
	var _interleaved: Dictionary = state.source_maps_custom_maps_state(maps)
	var third: Dictionary = state.source_maps_all_state(maps)
	var empty: Dictionary = state.source_maps_all_state([])
	var got: Array = result.get("maps", [])
	proof["all_returns_every_map"] = got.size() == 3
	proof["all_preserves_order"] = got[0].get("name") == "a" and got[1].get("name") == "b" and got[2].get("name") == "c"
	proof["all_empty_stays_empty"] = empty.get("maps", [1]).is_empty()
	proof["all_returns_array"] = typeof(result.get("maps")) == TYPE_ARRAY
	proof["all_returns_one_key_envelope"] = result.size() == 1 and result.has("maps")
	proof["all_deterministic"] = again == result
	proof["all_stateless_across_calls"] = third == result
	proof["all_result_has_maps_key"] = result.has("maps")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

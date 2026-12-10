extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.moddedMaps() (N2668):
	# core/src/mindustry/maps/Maps.java:
	#     public Seq<Map> moddedMaps(){
	# return maps.select(m -> m.mod != null);
	# Frame inputs are precomputed (see the register script).

	var maps: Array = [
		{"name": "a", "custom": true, "mod": null},
		{"name": "b", "custom": false, "mod": null},
		{"name": "c", "custom": false, "mod": "mod-c"},
		{"name": "d", "custom": true, "mod": "mod-d"},
	]
	var result: Dictionary = state.source_maps_modded_maps_state(maps)
	var again: Dictionary = state.source_maps_modded_maps_state(maps)
	var _interleaved: Dictionary = state.source_maps_custom_maps_state(maps)
	var third: Dictionary = state.source_maps_modded_maps_state(maps)
	var empty: Dictionary = state.source_maps_modded_maps_state([])
	var got: Array = result.get("maps", [])
	proof["modded_maps_returns_only_modded"] = got.size() == 2 and got[0].get("mod") == "mod-c" and got[1].get("mod") == "mod-d"
	proof["modded_maps_empty_when_none_modded"] = empty.get("maps", [1]).is_empty()
	proof["modded_maps_returns_array"] = typeof(result.get("maps")) == TYPE_ARRAY
	proof["modded_maps_returns_one_key_envelope"] = result.size() == 1 and result.has("maps")
	proof["modded_maps_deterministic"] = again == result
	proof["modded_maps_stateless_across_calls"] = third == result
	proof["modded_maps_result_has_maps_key"] = result.has("maps")
	proof["modded_maps_preserves_order"] = got[0].get("name") == "c" and got[1].get("name") == "d"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsModdedMapsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

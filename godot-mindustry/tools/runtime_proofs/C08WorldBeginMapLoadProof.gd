extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.beginMapLoad() (N2737, core/src/mindustry/core/World.java)
	var r: Dictionary = state.source_world_begin_map_load_state()
	proof["world_begin_map_load_generating"] = r.get("generating") == true
	proof["world_begin_map_load_event"] = r.get("event") == "WorldLoadBeginEvent"
	proof["world_begin_map_load_generating_bool"] = typeof(r.get("generating")) == TYPE_BOOL
	proof["world_begin_map_load_shape"] = r.keys() == ["generating", "event"]
	proof["world_begin_map_load_repeat"] = state.source_world_begin_map_load_state() == r
	proof["world_begin_map_load_event_name"] = r.get("event").ends_with("BeginEvent")
	proof["world_begin_map_load_not_end"] = r.get("event") != "WorldLoadEvent"
	var r2: Dictionary = state.source_world_begin_map_load_state()
	r2["generating"] = false
	proof["world_begin_map_load_fresh"] = state.source_world_begin_map_load_state().get("generating") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldBeginMapLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

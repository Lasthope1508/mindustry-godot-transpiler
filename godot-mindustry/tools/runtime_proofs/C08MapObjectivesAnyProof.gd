extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.any() (N2634):
# MapObjectives.any() (core/src/mindustry/game/MapObjectives.java):
# public boolean any(){
# return all.count(MapObjective::qualified) > 0;
# Frame: qualified() per objective is precomputed; the frame hands the qualified count.

	proof['map_objectives_any_some'] = map_objectives_state.source_map_objectives_any_state(2).get("any") == true
	proof['map_objectives_any_none'] = map_objectives_state.source_map_objectives_any_state(0).get("any") == false
	proof['map_objectives_any_one'] = map_objectives_state.source_map_objectives_any_state(1).get("any") == true
	proof['map_objectives_any_is_bool'] = typeof(map_objectives_state.source_map_objectives_any_state(2).get("any")) == TYPE_BOOL
	proof['map_objectives_any_idempotent'] = map_objectives_state.source_map_objectives_any_state(2) == map_objectives_state.source_map_objectives_any_state(2)
	proof['map_objectives_any_returns_bool'] = typeof(map_objectives_state.source_map_objectives_any_state(0).get("any")) == TYPE_BOOL
	proof['map_objectives_any_result_has_key'] = map_objectives_state.source_map_objectives_any_state(2).has("any")
	proof['map_objectives_any_result_size_one'] = map_objectives_state.source_map_objectives_any_state(2).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesAnyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

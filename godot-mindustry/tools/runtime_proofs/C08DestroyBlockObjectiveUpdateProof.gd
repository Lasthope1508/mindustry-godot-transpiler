extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.DestroyBlockObjective.update() (N2637):
# MapObjectives.DestroyBlockObjective.update() (core/src/mindustry/game/MapObjectives.java):
# public boolean update(){
# return build == null || build.team != team || build.block != block;
# Frame: world.build(pos.x, pos.y) is live; the frame hands the precomputed build presence/team/block.

	proof['destroy_block_objective_update_no_build'] = map_objectives_state.source_map_objectives_destroy_block_objective_update_state(false, "", "", "crux", "router").get("update") == true
	proof['destroy_block_objective_update_wrong_team'] = map_objectives_state.source_map_objectives_destroy_block_objective_update_state(true, "sharded", "router", "crux", "router").get("update") == true
	proof['destroy_block_objective_update_wrong_block'] = map_objectives_state.source_map_objectives_destroy_block_objective_update_state(true, "crux", "conveyor", "crux", "router").get("update") == true
	proof['destroy_block_objective_update_still_present'] = map_objectives_state.source_map_objectives_destroy_block_objective_update_state(true, "crux", "router", "crux", "router").get("update") == false
	proof['destroy_block_objective_update_is_bool'] = typeof(map_objectives_state.source_map_objectives_destroy_block_objective_update_state(true, "crux", "router", "crux", "router").get("update")) == TYPE_BOOL
	proof['destroy_block_objective_update_idempotent'] = map_objectives_state.source_map_objectives_destroy_block_objective_update_state(true, "crux", "router", "crux", "router") == map_objectives_state.source_map_objectives_destroy_block_objective_update_state(true, "crux", "router", "crux", "router")
	proof['destroy_block_objective_update_result_has_key'] = map_objectives_state.source_map_objectives_destroy_block_objective_update_state(true, "crux", "router", "crux", "router").has("update")
	proof['destroy_block_objective_update_result_size_one'] = map_objectives_state.source_map_objectives_destroy_block_objective_update_state(true, "crux", "router", "crux", "router").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DestroyBlockObjectiveUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

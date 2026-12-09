extends Node

const objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# MapObjectives.DestroyBlocksObjective.progress() (N2647):
# MapObjectives.DestroyBlocksObjective.progress() (MapObjectives.java:636-645):
#         public int progress(){
#             int count = 0;
#             for(var pos : positions){
#                 var build = world.build(pos.x, pos.y);
#                 if(build == null || build.team != team || build.block != block){
#                     count ++;
#                 }
#             }
#             return count;
#         }
# Frame: world.build(pos.x, pos.y) is live; the frame
# hands one precomputed bool per position (true when
# the build is null, on the wrong team or the wrong
# block); GD only counts the trues.

	proof['progress_value'] = objectives_state.source_map_objectives_destroy_blocks_objective_progress_state([true, false, true, false]).get("progress") == 2
	proof['progress_is_int'] = typeof(objectives_state.source_map_objectives_destroy_blocks_objective_progress_state([true]).get("progress")) == TYPE_INT
	proof['progress_idempotent'] = objectives_state.source_map_objectives_destroy_blocks_objective_progress_state([true, false]) == objectives_state.source_map_objectives_destroy_blocks_objective_progress_state([true, false])
	proof['progress_returns_int'] = typeof(objectives_state.source_map_objectives_destroy_blocks_objective_progress_state([true]).get("progress")) == TYPE_INT
	proof['progress_result_has_key'] = objectives_state.source_map_objectives_destroy_blocks_objective_progress_state([true]).has("progress")
	proof['progress_result_size_one'] = objectives_state.source_map_objectives_destroy_blocks_objective_progress_state([true]).size() == 1
	proof['progress_empty'] = objectives_state.source_map_objectives_destroy_blocks_objective_progress_state([]).get("progress") == 0
	proof['progress_all'] = objectives_state.source_map_objectives_destroy_blocks_objective_progress_state([true, true, true]).get("progress") == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DestroyBlocksObjectiveProgressProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

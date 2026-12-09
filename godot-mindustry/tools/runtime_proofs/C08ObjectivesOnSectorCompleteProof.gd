extends Node

const game_state := preload("res://src/game/SourceObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Objectives.OnSector.complete() (N2635):
# Objectives.OnSector.complete() (core/src/mindustry/game/Objectives.java):
#         public boolean complete(){
#             return preset.sector.hasBase();
# Frame: The hasBase() predicate is live; the frame hands the resolved bool.

	proof['objectives_onsector_complete_basic'] = game_state.source_objectives_onsector_complete_state(true).get("complete") == true
	proof['objectives_onsector_complete_second'] = game_state.source_objectives_onsector_complete_state(false).get("complete") == false
	proof['objectives_onsector_complete_is_bool'] = typeof(game_state.source_objectives_onsector_complete_state(true).get("complete")) == TYPE_BOOL
	proof['objectives_onsector_complete_idempotent'] = game_state.source_objectives_onsector_complete_state(true) == game_state.source_objectives_onsector_complete_state(true)
	proof['objectives_onsector_complete_returns_bool'] = typeof(game_state.source_objectives_onsector_complete_state(false).get("complete")) == TYPE_BOOL
	proof['objectives_onsector_complete_result_has_key'] = game_state.source_objectives_onsector_complete_state(true).has("complete")
	proof['objectives_onsector_complete_result_size_one'] = game_state.source_objectives_onsector_complete_state(true).size() == 1
	proof['objectives_onsector_complete_false_case'] = game_state.source_objectives_onsector_complete_state(false).get("complete") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ObjectivesOnSectorCompleteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

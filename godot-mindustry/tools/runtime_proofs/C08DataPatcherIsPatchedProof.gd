extends Node

const patcher_state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- DataPatcher.isPatched(Object) (N2631):
# DataPatcher.isPatched(Object) (core/src/mindustry/mod/DataPatcher.java):
#     public boolean isPatched(Object object){
#         return usedpatches.contains(object);
# usedpatches.contains(object) arrives precomputed as `patched`; GD only echoes it.

	proof["data_patcher_is_patched_true"] = patcher_state.source_data_patcher_is_patched_state(true).get("is_patched") == true
	proof["data_patcher_is_patched_false"] = patcher_state.source_data_patcher_is_patched_state(false).get("is_patched") == false
	proof["data_patcher_is_patched_true_is_bool"] = typeof(patcher_state.source_data_patcher_is_patched_state(true).get("is_patched")) == TYPE_BOOL
	proof["data_patcher_is_patched_false_is_bool"] = typeof(patcher_state.source_data_patcher_is_patched_state(false).get("is_patched")) == TYPE_BOOL
	proof["data_patcher_is_patched_idempotent"] = patcher_state.source_data_patcher_is_patched_state(true) == patcher_state.source_data_patcher_is_patched_state(true)
	var result: Dictionary = patcher_state.source_data_patcher_is_patched_state(true)
	proof["data_patcher_is_patched_returns_bool"] = typeof(result.get("is_patched")) == TYPE_BOOL
	proof["data_patcher_is_patched_result_has_key"] = result.has("is_patched")
	proof["data_patcher_is_patched_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherIsPatchedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

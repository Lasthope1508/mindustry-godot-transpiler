extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- BeControl.isUpdateAvailable() (N2630):
# BeControl.isUpdateAvailable() (core/src/mindustry/net/BeControl.java):
#     public boolean isUpdateAvailable(){
#         return updateAvailable;
# A plain field read; the update check itself is live and not ported.

	var result: Dictionary = net_state.source_be_control_is_update_available_state(true)
	proof["be_control_is_update_available_true"] = result.get("is_update_available") == true
	proof["be_control_is_update_available_false"] = net_state.source_be_control_is_update_available_state(false).get("is_update_available") == false
	proof["be_control_is_update_available_returns_bool"] = typeof(result.get("is_update_available")) == TYPE_BOOL
	proof["be_control_is_update_available_is_bool_not_int"] = typeof(result.get("is_update_available")) != TYPE_INT
	proof["be_control_is_update_available_result_has_key"] = result.has("is_update_available")
	proof["be_control_is_update_available_result_size_one"] = result.size() == 1
	var again: Dictionary = net_state.source_be_control_is_update_available_state(true)
	proof["be_control_is_update_available_deterministic"] = again == result
	proof["be_control_is_update_available_not_null"] = result.get("is_update_available") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BeControlIsUpdateAvailableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

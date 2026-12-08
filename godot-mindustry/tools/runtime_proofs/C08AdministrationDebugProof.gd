extends Node

const admin_state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Administration.debug() (N2630):
# Administration.debug() (core/src/mindustry/net/Administration.java):
#     private static boolean debug(){
#         return Config.debug.bool();
# Private static; Config.bool() is a settings read, the frame supplies the already resolved bool.

	var result: Dictionary = admin_state.source_administration_debug_state(true)
	proof["administration_debug_true"] = result.get("debug") == true
	proof["administration_debug_false"] = admin_state.source_administration_debug_state(false).get("debug") == false
	proof["administration_debug_returns_bool"] = typeof(result.get("debug")) == TYPE_BOOL
	proof["administration_debug_is_bool_not_int"] = typeof(result.get("debug")) != TYPE_INT
	proof["administration_debug_result_has_key"] = result.has("debug")
	proof["administration_debug_result_size_one"] = result.size() == 1
	var again: Dictionary = admin_state.source_administration_debug_state(true)
	proof["administration_debug_deterministic"] = again == result
	proof["administration_debug_not_null"] = result.get("debug") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationDebugProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

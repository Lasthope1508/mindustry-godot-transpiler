extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.getLogicId() (N2613):
	# UnlockableContent.java:136-137:
	# public int getLogicId(){
	# return logicVars.lookupLogicId(this);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_unlockable_content_get_logic_id_state(42)
	proof["logic_id_returns_lookup_value"] = result.get("logic_id") == 42
	var zero: Dictionary = state.source_unlockable_content_get_logic_id_state(0)
	proof["logic_id_zero"] = zero.get("logic_id") == 0
	var large: Dictionary = state.source_unlockable_content_get_logic_id_state(100000)
	proof["logic_id_large_value"] = large.get("logic_id") == 100000
	proof["logic_id_is_int"] = typeof(result.get("logic_id")) == TYPE_INT
	proof["logic_id_returns_one_key_envelope"] = result.size() == 1 and result.has("logic_id")
	proof["logic_id_result_has_logic_id_key"] = result.has("logic_id")
	var again: Dictionary = state.source_unlockable_content_get_logic_id_state(42)
	proof["logic_id_deterministic"] = again == result
	var third: Dictionary = state.source_unlockable_content_get_logic_id_state(42)
	proof["logic_id_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentGetLogicIdProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

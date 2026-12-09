extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readAction(Reads) (N2611):
	# TypeIO.java:1024-1025:
	# public static AdminAction readAction(Reads read){
	# return AdminAction.all[read.b()];
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_action_state(2)
	proof["action_is_read_index"] = result.get("action") == 2
	proof["action_is_int"] = typeof(result.get("action")) == TYPE_INT
	var zero: Dictionary = state.source_type_io_read_action_state(0)
	proof["action_zero_is_valid"] = zero.get("action") == 0
	proof["action_returns_one_key_envelope"] = result.size() == 1 and result.has("action")
	proof["action_result_has_action_key"] = result.has("action")
	var again: Dictionary = state.source_type_io_read_action_state(2)
	proof["action_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_action_state(2)
	proof["action_stateless_across_calls"] = third == result
	proof["action_not_null"] = result.get("action") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadActionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

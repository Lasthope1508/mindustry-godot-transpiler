extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readKick(Reads) (N2622):
	# TypeIO.java:829-831:
	# public static KickReason readKick(Reads read){
	# return KickReason.all[read.b()];
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_kick_state(0)
	proof["kick_zero_is_kick"] = result.get("kick_reason") == "KickReason.kick"
	proof["kick_five_is_recent_kick"] = state.source_type_io_read_kick_state(5).get("kick_reason") == "KickReason.recentKick"
	proof["kick_last_is_server_restarting"] = state.source_type_io_read_kick_state(15).get("kick_reason") == "KickReason.serverRestarting"
	proof["kick_is_string"] = typeof(result.get("kick_reason")) == TYPE_STRING
	proof["kick_returns_one_key_envelope"] = result.size() == 1 and result.has("kick_reason")
	proof["kick_result_has_kick_reason_key"] = result.has("kick_reason")
	var again: Dictionary = state.source_type_io_read_kick_state(0)
	proof["kick_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_kick_state(0)
	proof["kick_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadKickProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

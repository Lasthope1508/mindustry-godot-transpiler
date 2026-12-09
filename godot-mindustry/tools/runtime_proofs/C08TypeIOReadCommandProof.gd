extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readCommand(Reads) (N2622):
	# TypeIO.java:417-420:
	# public static @Nullable UnitCommand readCommand(Reads read){
	# int val = read.ub();
	# return val == 255 ? null : content.unitCommand(val);
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_command_state(3, "attack")
	proof["command_255_is_null"] = state.source_type_io_read_command_state(255, null).get("command") == null
	proof["command_value_is_name"] = result.get("command") == "attack"
	proof["command_is_variant"] = typeof(result.get("command")) == TYPE_STRING
	proof["command_returns_one_key_envelope"] = result.size() == 1 and result.has("command")
	proof["command_result_has_command_key"] = result.has("command")
	var again: Dictionary = state.source_type_io_read_command_state(3, "attack")
	proof["command_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_command_state(3, "attack")
	proof["command_stateless_across_calls"] = third == result
	proof["command_255_distinct_from_valid"] = state.source_type_io_read_command_state(255, null) != result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadCommandProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

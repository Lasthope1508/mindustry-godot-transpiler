extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readStance(Reads) (N2622):
	# TypeIO.java:426-430:
	# public static UnitStance readStance(Reads read){
	# int val = read.ub();
	# return val == 255 || val >= content.unitStances().size ? UnitStance.stop : content.unitStance(val);
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var names: Array = ["stop", "holdfire", "patrol"]
	var result: Dictionary = state.source_type_io_read_stance_state(1, names)
	proof["stance_255_is_stop"] = state.source_type_io_read_stance_state(255, names).get("stance") == "stop"
	proof["stance_out_of_range_is_stop"] = state.source_type_io_read_stance_state(5, names).get("stance") == "stop"
	proof["stance_value_is_name"] = result.get("stance") == "holdfire"
	proof["stance_is_string"] = typeof(result.get("stance")) == TYPE_STRING
	proof["stance_returns_one_key_envelope"] = result.size() == 1 and result.has("stance")
	proof["stance_result_has_stance_key"] = result.has("stance")
	var again: Dictionary = state.source_type_io_read_stance_state(1, names)
	proof["stance_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_stance_state(1, names)
	proof["stance_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadStanceProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

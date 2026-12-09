extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readAbilities(Reads) (N2654):
	# TypeIO.java:341-344:
	# public static Ability[] readAbilities(Reads read){
	# read.skip(read.b());
	# return noAbilities;
	# }
	# Frame: the GD function receives the
	# already-read byte length (the number of
	# bytes the Java skip consumes) and always
	# returns the empty noAbilities array -- the
	# skipped bytes are never decoded.

	var result: Dictionary = state.source_type_io_read_abilities_state(5)
	proof["abilities_skip_is_empty"] = result.get("abilities") == []
	proof["abilities_zero_is_empty"] = state.source_type_io_read_abilities_state(0).get("abilities") == []
	proof["abilities_is_array"] = typeof(result.get("abilities")) == TYPE_ARRAY
	proof["abilities_returns_one_key_envelope"] = result.size() == 1 and result.has("abilities")
	proof["abilities_result_has_abilities_key"] = result.has("abilities")
	var again: Dictionary = state.source_type_io_read_abilities_state(5)
	proof["abilities_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_abilities_state(5)
	proof["abilities_stateless_across_calls"] = third == result
	proof["abilities_same_result_any_length"] = state.source_type_io_read_abilities_state(0).get("abilities") == state.source_type_io_read_abilities_state(9).get("abilities")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadAbilitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

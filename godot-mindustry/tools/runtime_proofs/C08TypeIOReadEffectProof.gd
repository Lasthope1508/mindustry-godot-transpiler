extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readEffect(Reads) (N2611):
	# TypeIO.java:1040-1041:
	# public static Effect readEffect(Reads read){
	# return Effect.get(read.us());
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_effect_state(42)
	proof["effect_is_read_id"] = result.get("effect") == 42
	proof["effect_is_int"] = typeof(result.get("effect")) == TYPE_INT
	var zero: Dictionary = state.source_type_io_read_effect_state(0)
	proof["effect_zero_is_valid"] = zero.get("effect") == 0
	proof["effect_returns_one_key_envelope"] = result.size() == 1 and result.has("effect")
	proof["effect_result_has_effect_key"] = result.has("effect")
	var again: Dictionary = state.source_type_io_read_effect_state(42)
	proof["effect_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_effect_state(42)
	proof["effect_stateless_across_calls"] = third == result
	proof["effect_not_null"] = result.get("effect") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadEffectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

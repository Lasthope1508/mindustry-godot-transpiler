extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readVec2(Reads) (N2611):
	# TypeIO.java:913-914:
	# public static Vec2 readVec2(Reads read){
	# return new Vec2(read.f(), read.f());
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_vec2_state(3.25, 4.75)
	proof["vec2_x_is_read_value"] = result.get("x") == 3.25
	proof["vec2_y_is_read_value"] = result.get("y") == 4.75
	proof["vec2_result_types_are_float"] = typeof(result.get("x")) == TYPE_FLOAT and typeof(result.get("y")) == TYPE_FLOAT
	proof["vec2_returns_two_key_envelope"] = result.size() == 2 and result.has("x") and result.has("y")
	var via_base: Dictionary = state.source_type_io_read_vec2_vec2_state(9.0, 9.0, 3.25, 4.75)
	proof["vec2_matches_base_overload"] = via_base == result
	var again: Dictionary = state.source_type_io_read_vec2_state(3.25, 4.75)
	proof["vec2_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_vec2_state(3.25, 4.75)
	proof["vec2_stateless_across_calls"] = third == result
	proof["vec2_not_null"] = result.get("x") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadVec2Proof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

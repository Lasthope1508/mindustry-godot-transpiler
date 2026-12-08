extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Streamable.StreamBuilder.progress() (N2617):
	# Streamable.java:51-53:
	# public float progress(){
	# return (float)received / total;
	# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies the received
	# and total fields; GD applies the float division. total = 0 gives
	# inf/NaN on both sides; proofs pin ordinary values only.
	var half: Dictionary = state.source_stream_builder_progress_state(50, 100)
	proof["progress_half"] = half.get("progress", 0.0) == 0.5
	var full: Dictionary = state.source_stream_builder_progress_state(100, 100)
	proof["progress_full"] = full.get("progress", 0.0) == 1.0
	var zero: Dictionary = state.source_stream_builder_progress_state(0, 100)
	proof["progress_zero"] = zero.get("progress", 1.0) == 0.0
	proof["progress_returns_one_key_envelope"] = half.size() == 1 and half.has("progress")
	proof["progress_result_has_progress_key"] = half.has("progress")
	var again: Dictionary = state.source_stream_builder_progress_state(50, 100)
	proof["progress_deterministic"] = again == half
	var third: Dictionary = state.source_stream_builder_progress_state(50, 100)
	proof["progress_stateless_across_calls"] = third == half
	proof["progress_output_is_float"] = typeof(half.get("progress")) == TYPE_FLOAT
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StreamBuilderProgressProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

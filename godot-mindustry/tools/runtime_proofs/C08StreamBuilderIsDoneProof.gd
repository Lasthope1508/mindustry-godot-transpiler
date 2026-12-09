extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Streamable.StreamBuilder.isDone() (N2617):
	# Streamable.java:74-76:
	# public boolean isDone(){
	# return received >= total;
	# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies the received
	# and total fields; GD applies the >= comparison.
	var equal: Dictionary = state.source_stream_builder_is_done_state(100, 100)
	proof["is_done_when_received_equals_total"] = equal.get("is_done", false) == true
	var less: Dictionary = state.source_stream_builder_is_done_state(50, 100)
	proof["is_done_false_when_less"] = less.get("is_done", true) == false
	var more: Dictionary = state.source_stream_builder_is_done_state(150, 100)
	proof["is_done_when_received_exceeds_total"] = more.get("is_done", false) == true
	proof["is_done_returns_one_key_envelope"] = equal.size() == 1 and equal.has("is_done")
	proof["is_done_result_has_is_done_key"] = equal.has("is_done")
	var again: Dictionary = state.source_stream_builder_is_done_state(100, 100)
	proof["is_done_deterministic"] = again == equal
	var third: Dictionary = state.source_stream_builder_is_done_state(100, 100)
	proof["is_done_stateless_across_calls"] = third == equal
	proof["is_done_output_is_bool"] = typeof(equal.get("is_done")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StreamBuilderIsDoneProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

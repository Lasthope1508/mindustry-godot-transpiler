extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readLiquid(Reads) (N2650):
	# TypeIO.java:1087-1090:
	# public static Liquid readLiquid(Reads read){
	# short id = read.s();
	# return id == -1 ? null : content.liquid(id);
	# Frame: the GD function receives the
	# already-read short and the liquid name the
	# frame resolved from content.liquid(id);
	# -1 means "no liquid" and the result is null.

	var result: Dictionary = state.source_type_io_read_liquid_state(2, "water")
	proof["liquid_minus_one_is_null"] = state.source_type_io_read_liquid_state(-1, null).get("liquid") == null
	proof["liquid_value_is_name"] = result.get("liquid") == "water"
	proof["liquid_is_variant"] = typeof(result.get("liquid")) == TYPE_STRING
	proof["liquid_returns_one_key_envelope"] = result.size() == 1 and result.has("liquid")
	proof["liquid_result_has_liquid_key"] = result.has("liquid")
	var again: Dictionary = state.source_type_io_read_liquid_state(2, "water")
	proof["liquid_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_liquid_state(2, "water")
	proof["liquid_stateless_across_calls"] = third == result
	proof["liquid_zero_is_name"] = state.source_type_io_read_liquid_state(0, "slag").get("liquid") == "slag"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadLiquidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

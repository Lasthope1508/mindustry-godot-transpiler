extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readUnitType(Reads) (N2611):
	# TypeIO.java:1032-1033:
	# public static UnitType readUnitType(Reads read){
	# return content.getByID(ContentType.unit, read.s());
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_unit_type_state(17)
	proof["unit_type_is_read_id"] = result.get("unit_type") == 17
	proof["unit_type_is_int"] = typeof(result.get("unit_type")) == TYPE_INT
	var zero: Dictionary = state.source_type_io_read_unit_type_state(0)
	proof["unit_type_zero_is_valid"] = zero.get("unit_type") == 0
	proof["unit_type_returns_one_key_envelope"] = result.size() == 1 and result.has("unit_type")
	proof["unit_type_result_has_unit_type_key"] = result.has("unit_type")
	var again: Dictionary = state.source_type_io_read_unit_type_state(17)
	proof["unit_type_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_unit_type_state(17)
	proof["unit_type_stateless_across_calls"] = third == result
	proof["unit_type_not_null"] = result.get("unit_type") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadUnitTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

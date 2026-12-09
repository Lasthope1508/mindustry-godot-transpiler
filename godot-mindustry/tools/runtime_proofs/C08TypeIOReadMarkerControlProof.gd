extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readMarkerControl(Reads) (N2622):
	# TypeIO.java:837-839:
	# public static LMarkerControl readMarkerControl(Reads read){
	# return LMarkerControl.all[read.ub()];
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_marker_control_state(0)
	proof["marker_zero_is_remove"] = result.get("marker_control") == "LMarkerControl.remove"
	proof["marker_four_is_pos"] = state.source_type_io_read_marker_control_state(4).get("marker_control") == "LMarkerControl.pos"
	proof["marker_last_is_colori"] = state.source_type_io_read_marker_control_state(24).get("marker_control") == "LMarkerControl.colori"
	proof["marker_is_string"] = typeof(result.get("marker_control")) == TYPE_STRING
	proof["marker_returns_one_key_envelope"] = result.size() == 1 and result.has("marker_control")
	proof["marker_result_has_marker_control_key"] = result.has("marker_control")
	var again: Dictionary = state.source_type_io_read_marker_control_state(0)
	proof["marker_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_marker_control_state(0)
	proof["marker_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

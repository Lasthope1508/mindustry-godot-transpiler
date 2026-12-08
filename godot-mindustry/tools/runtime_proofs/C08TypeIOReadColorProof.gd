extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readColor(Reads) (N2611):
	# TypeIO.java:1048-1049:
	# public static Color readColor(Reads read){
	# return new Color(read.i());
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_color_state(4286578752)
	proof["color_r_decodes_high_byte"] = result.get("r") == 1.0
	proof["color_g_decodes_second_byte"] = result.get("g") == 128.0 / 255.0
	proof["color_b_decodes_third_byte"] = result.get("b") == 0.0
	proof["color_a_decodes_low_byte"] = result.get("a") == 64.0 / 255.0
	proof["color_channels_are_floats"] = typeof(result.get("r")) == TYPE_FLOAT and typeof(result.get("g")) == TYPE_FLOAT and typeof(result.get("b")) == TYPE_FLOAT and typeof(result.get("a")) == TYPE_FLOAT
	proof["color_returns_four_key_envelope"] = result.size() == 4 and result.has("r") and result.has("g") and result.has("b") and result.has("a")
	var again: Dictionary = state.source_type_io_read_color_state(4286578752)
	proof["color_deterministic"] = again == result
	proof["color_not_null"] = result.get("r") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

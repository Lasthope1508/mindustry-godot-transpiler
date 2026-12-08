extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readColor(Reads, Color) (N2611):
	# TypeIO.java:1052-1053:
	# public static Color readColor(Reads read, Color color){
	# return color.set(read.i());
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_color_color_state(4286578752, 0.1, 0.2, 0.3, 0.4)
	proof["color_color_r_decodes_high_byte"] = result.get("r") == 1.0
	proof["color_color_a_decodes_low_byte"] = result.get("a") == 64.0 / 255.0
	var other_color: Dictionary = state.source_type_io_read_color_color_state(4286578752, 0.9, 0.8, 0.7, 0.6)
	proof["color_color_ignores_existing_color"] = other_color == result
	var plain: Dictionary = state.source_type_io_read_color_state(4286578752)
	proof["color_color_matches_plain_overload"] = plain == result
	proof["color_color_channels_are_floats"] = typeof(result.get("r")) == TYPE_FLOAT and typeof(result.get("g")) == TYPE_FLOAT and typeof(result.get("b")) == TYPE_FLOAT and typeof(result.get("a")) == TYPE_FLOAT
	proof["color_color_returns_four_key_envelope"] = result.size() == 4 and result.has("r") and result.has("g") and result.has("b") and result.has("a")
	var again: Dictionary = state.source_type_io_read_color_color_state(4286578752, 0.1, 0.2, 0.3, 0.4)
	proof["color_color_deterministic"] = again == result
	proof["color_color_not_null"] = result.get("r") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadColorColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

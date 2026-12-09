extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readTraceInfo(Reads) (N2611):
	# TypeIO.java:1221-1222:
	# public static TraceInfo readTraceInfo(Reads read){
	# return new TraceInfo(readString(read), readString(read), readString(read), read.b() == 1, read.b() == 1, read.i(), read.i(), readStrings(read), readStrings(read));
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_trace_info_state("1.2.3.4", "uuid-x", "en_US", true, false, 7, 2, ["1.2.3.4", "5.6.7.8"], ["alpha", "beta"])
	proof["trace_info_strings_match"] = result.get("ip") == "1.2.3.4" and result.get("uuid") == "uuid-x" and result.get("locale") == "en_US"
	proof["trace_info_modded_is_read_bool"] = result.get("modded") == true and typeof(result.get("modded")) == TYPE_BOOL
	proof["trace_info_mobile_is_read_bool"] = result.get("mobile") == false and typeof(result.get("mobile")) == TYPE_BOOL
	proof["trace_info_counts_match"] = result.get("times_joined") == 7 and result.get("times_kicked") == 2 and typeof(result.get("times_joined")) == TYPE_INT
	proof["trace_info_ips_match"] = result.get("ips") == ["1.2.3.4", "5.6.7.8"]
	proof["trace_info_names_match"] = result.get("names") == ["alpha", "beta"]
	proof["trace_info_returns_nine_key_envelope"] = result.size() == 9
	var again: Dictionary = state.source_type_io_read_trace_info_state("1.2.3.4", "uuid-x", "en_US", true, false, 7, 2, ["1.2.3.4", "5.6.7.8"], ["alpha", "beta"])
	proof["trace_info_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadTraceInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

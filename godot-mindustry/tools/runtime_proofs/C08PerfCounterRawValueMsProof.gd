extends Node

const perf_counter_state := preload("res://src/game/SourcePerfCounterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PerfCounter.rawValueMs() (N2600):
	# PerfCounter.rawValueMs() (PerfCounter.java:49-51):
	#     public float rawValueMs(){
	#         return mean.rawMean() / Time.nanosPerMilli;
	#     }
	# A pure accessor: the frame passes only the
	# precomputed float mean (WindowedMean.rawMean(),
	# arc WindowedMean.java:87), never a live
	# WindowedMean object -- mean is a field of the
	# PerfCounter enum (PerfCounter.java:26).
	# Time.nanosPerMilli = 1000000 (arc Time.java:19);
	# the GD function divides by the float literal
	# 1000000.0 so the result stays a float. The
	# proof drives the function with synthetic
	# frames (no live game state) and pins the
	# division on shared inputs with the rawValueNs
	# sibling (raw_mean 1500000 -> ms 1.5, ns
	# 1500000). TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script
	# all take the sign of the first zero constant
	# in the file -- this proof uses no -0.0
	# literal, and float results are compared with
	# is_equal_approx, never `==` on computed
	# fractions.

	# The mean in nanoseconds is divided by a
	# million to give milliseconds.
	proof["raw_value_ms_divides_by_million"] = is_equal_approx(
		perf_counter_state.source_perf_counter_raw_value_ms_state(1500000.0)["raw_value_ms"], 1.5
	)

	# A zero mean gives zero milliseconds.
	proof["raw_value_ms_zero_is_zero"] = (
		perf_counter_state.source_perf_counter_raw_value_ms_state(0.0)["raw_value_ms"] == 0.0
	)

	# The result is a real float (TYPE_FLOAT), not
	# int.
	proof["raw_value_ms_result_is_float"] = (
		typeof(perf_counter_state.source_perf_counter_raw_value_ms_state(1500000.0)["raw_value_ms"]) == TYPE_FLOAT
		and typeof(perf_counter_state.source_perf_counter_raw_value_ms_state(0.0)["raw_value_ms"]) == TYPE_FLOAT
	)

	# The result is the one-key envelope
	# {"raw_value_ms": ...}.
	var ms_envelope: Dictionary = perf_counter_state.source_perf_counter_raw_value_ms_state(1500000.0)
	var zero_envelope: Dictionary = perf_counter_state.source_perf_counter_raw_value_ms_state(0.0)
	proof["raw_value_ms_returns_one_key_envelope"] = (
		ms_envelope.size() == 1
		and ms_envelope.has("raw_value_ms")
		and zero_envelope.size() == 1
		and zero_envelope.has("raw_value_ms")
	)

	# The envelope carries the divided value through.
	proof["raw_value_ms_envelope_value"] = (
		is_equal_approx(ms_envelope["raw_value_ms"], 1.5)
		and typeof(ms_envelope["raw_value_ms"]) == TYPE_FLOAT
	)

	# A fractional millisecond survives the division.
	proof["raw_value_ms_fractional_value"] = is_equal_approx(
		perf_counter_state.source_perf_counter_raw_value_ms_state(500000.0)["raw_value_ms"], 0.5
	)

	# A large mean divides exactly.
	proof["raw_value_ms_large_value"] = is_equal_approx(
		perf_counter_state.source_perf_counter_raw_value_ms_state(123456789.0)["raw_value_ms"], 123.456789
	)

	# The division is deterministic across calls.
	proof["raw_value_ms_deterministic"] = is_equal_approx(
		perf_counter_state.source_perf_counter_raw_value_ms_state(1500000.0)["raw_value_ms"],
		perf_counter_state.source_perf_counter_raw_value_ms_state(1500000.0)["raw_value_ms"]
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PerfCounterRawValueMsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const perf_counter_state := preload("res://src/game/SourcePerfCounterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PerfCounter.rawValueNs() (N2600):
	# PerfCounter.rawValueNs() (PerfCounter.java:53-55):
	#     public long rawValueNs(){
	#         return (long)mean.rawMean();
	#     }
	# A pure accessor: the frame passes only the
	# precomputed float mean (WindowedMean.rawMean(),
	# arc WindowedMean.java:87), never a live
	# WindowedMean object -- mean is a field of the
	# PerfCounter enum (PerfCounter.java:26).
	# Java (long) TRUNCATES toward zero -- it does
	# NOT round and does NOT floor -- and GD int()
	# has the same semantics. The proof drives the
	# function with synthetic frames (no live game
	# state) and pins truncation on both signs, on
	# the shared input with the rawValueMs sibling
	# (raw_mean 1500000 -> ms 1.5, ns 1500000).
	# TRAP: never use round() -- 1500000.9 must
	# give 1500000 and -1500000.9 must give
	# -1500000.

	# A fractional mean truncates toward zero.
	proof["raw_value_ns_truncates_fraction"] = (
		perf_counter_state.source_perf_counter_raw_value_ns_state(1500000.9)["raw_value_ns"] == 1500000
	)

	# A negative fractional mean truncates toward
	# zero, NOT toward negative infinity (floor
	# would give -1500001).
	proof["raw_value_ns_negative_truncates_toward_zero"] = (
		perf_counter_state.source_perf_counter_raw_value_ns_state(-1500000.9)["raw_value_ns"] == -1500000
	)

	# The result is a real int (TYPE_INT), not
	# float.
	proof["raw_value_ns_result_is_int"] = (
		typeof(perf_counter_state.source_perf_counter_raw_value_ns_state(1500000.9)["raw_value_ns"]) == TYPE_INT
		and typeof(perf_counter_state.source_perf_counter_raw_value_ns_state(0.0)["raw_value_ns"]) == TYPE_INT
	)

	# The result is the one-key envelope
	# {"raw_value_ns": ...}.
	var ns_envelope: Dictionary = perf_counter_state.source_perf_counter_raw_value_ns_state(1500000.0)
	var zero_envelope: Dictionary = perf_counter_state.source_perf_counter_raw_value_ns_state(0.0)
	proof["raw_value_ns_returns_one_key_envelope"] = (
		ns_envelope.size() == 1
		and ns_envelope.has("raw_value_ns")
		and zero_envelope.size() == 1
		and zero_envelope.has("raw_value_ns")
	)

	# The envelope carries the truncated value through.
	proof["raw_value_ns_envelope_value"] = (
		ns_envelope["raw_value_ns"] == 1500000
		and typeof(ns_envelope["raw_value_ns"]) == TYPE_INT
	)

	# A zero mean gives zero nanoseconds.
	proof["raw_value_ns_zero_is_zero"] = (
		perf_counter_state.source_perf_counter_raw_value_ns_state(0.0)["raw_value_ns"] == 0
	)

	# A sub-million mean truncates to its whole part.
	proof["raw_value_ns_small_value_truncates"] = (
		perf_counter_state.source_perf_counter_raw_value_ns_state(999999.9)["raw_value_ns"] == 999999
	)

	# The truncation is deterministic across calls.
	proof["raw_value_ns_deterministic"] = (
		perf_counter_state.source_perf_counter_raw_value_ns_state(1500000.9)["raw_value_ns"] == perf_counter_state.source_perf_counter_raw_value_ns_state(1500000.9)["raw_value_ns"]
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PerfCounterRawValueNsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

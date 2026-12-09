extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readMounts(Reads) (N2654):
	# TypeIO.java:309-313:
	# public static WeaponMount[] readMounts(Reads read){
	# read.skip(read.b() * (1 + 4 + 4));
	# return noMounts;
	# }
	# Frame: the GD function receives the
	# already-read byte length; the Java skip
	# consumes length * 9 bytes (1 state byte +
	# 4 + 4 aim floats per mount) and the result
	# is always the empty noMounts array -- the
	# skipped bytes are never decoded.

	var result: Dictionary = state.source_type_io_read_mounts_state(3)
	proof["mounts_skip_is_empty"] = result.get("mounts") == []
	proof["mounts_zero_is_empty"] = state.source_type_io_read_mounts_state(0).get("mounts") == []
	proof["mounts_is_array"] = typeof(result.get("mounts")) == TYPE_ARRAY
	proof["mounts_returns_one_key_envelope"] = result.size() == 1 and result.has("mounts")
	proof["mounts_result_has_mounts_key"] = result.has("mounts")
	var again: Dictionary = state.source_type_io_read_mounts_state(3)
	proof["mounts_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_mounts_state(3)
	proof["mounts_stateless_across_calls"] = third == result
	proof["mounts_same_result_any_length"] = state.source_type_io_read_mounts_state(0).get("mounts") == state.source_type_io_read_mounts_state(7).get("mounts")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadMountsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

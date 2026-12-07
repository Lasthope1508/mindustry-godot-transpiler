extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Streamable.incremental() (N2602):
	# Streamable.incremental() (Streamable.java:
	# 23-25):
	#     public boolean incremental(){
	#         return false;
	#     }
	# A trivial default: a stream is handled all
	# at once when received, not incrementally.
	# The proof calls the pure function with no
	# inputs (no live tick, no game state) and
	# pins the constant false as a real bool.
	# TRAP (bool, not int): comparing a bool
	# against an int is a script error in
	# GDScript, so the type pins use typeof
	# checks only. NOT the inner StreamBuilder
	# class -- that is a later spare.

	# The value is exactly the constant false.
	var result: Dictionary = net_state.source_streamable_incremental_state()
	proof["streamable_incremental_returns_false"] = result.get("incremental") == false

	# The result is a real bool.
	proof["streamable_incremental_result_is_bool"] = typeof(result.get("incremental")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["streamable_incremental_is_bool_not_int"] = typeof(result.get("incremental")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["streamable_incremental_returns_one_key_envelope"] = result.size() == 1 and result.has("incremental")

	# The result carries the incremental key.
	proof["streamable_incremental_result_has_incremental_key"] = result.has("incremental")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = net_state.source_streamable_incremental_state()
	proof["streamable_incremental_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = net_state.source_streamable_incremental_state()
	proof["streamable_incremental_stateless_across_calls"] = third == result

	# The value is never null.
	proof["streamable_incremental_not_null"] = result.get("incremental") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StreamableIncrementalProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

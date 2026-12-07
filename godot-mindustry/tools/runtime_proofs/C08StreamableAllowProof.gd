extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Streamable.allow(boolean) (N2602):
	# Streamable.allow(boolean) (Streamable.java:
	# 18-20), an override of the Packet method:
	#     public boolean allow(boolean server){
	#         return !server;
	#     }
	# Unlike the base, this body reads the
	# parameter: only the client side may receive
	# a stream. The proof drives the function with
	# synthetic bool frames (no live tick, no game
	# state) and pins the full truth table. TRAP
	# (bool, not int): comparing a bool against an
	# int is a script error in GDScript, so the
	# type pins use typeof checks only.

	# Server side: not allowed.
	proof["streamable_allow_server_true_returns_false"] = net_state.source_streamable_allow_state(true).get("allow") == false

	# Client side: allowed.
	proof["streamable_allow_server_false_returns_true"] = net_state.source_streamable_allow_state(false).get("allow") == true

	# The result is a real bool.
	proof["streamable_allow_result_is_bool"] = typeof(net_state.source_streamable_allow_state(true).get("allow")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["streamable_allow_is_bool_not_int"] = typeof(net_state.source_streamable_allow_state(false).get("allow")) != TYPE_INT

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = net_state.source_streamable_allow_state(true)
	proof["streamable_allow_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("allow")

	# Repeated calls with the same input agree.
	proof["streamable_allow_deterministic"] = net_state.source_streamable_allow_state(true) == one_key_result

	# The result is the negation of the input on
	# both branches.
	proof["streamable_allow_negates_input"] = net_state.source_streamable_allow_state(true).get("allow") == (not true) and net_state.source_streamable_allow_state(false).get("allow") == (not false)

	# The value is never null.
	proof["streamable_allow_not_null"] = net_state.source_streamable_allow_state(true).get("allow") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StreamableAllowProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

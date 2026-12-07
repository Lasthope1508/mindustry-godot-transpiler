extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Packet.allow(boolean) (N2602):
	# Packet.allow(boolean) (Packet.java:25-27):
	#     public boolean allow(boolean server){
	#         return true;
	#     }
	# The body never reads the server parameter --
	# a base packet is always allowed -- so the GD
	# function takes no params. The proof calls
	# the pure function with no inputs (no live
	# tick, no game state) and pins the constant
	# true as a real bool. TRAP (bool, not int):
	# comparing a bool against an int is a script
	# error in GDScript, so the type pins use
	# typeof checks only.

	# The value is exactly the constant true.
	var result: Dictionary = net_state.source_packet_allow_state()
	proof["packet_allow_returns_true"] = result.get("allow") == true

	# The result is a real bool.
	proof["packet_allow_result_is_bool"] = typeof(result.get("allow")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["packet_allow_is_bool_not_int"] = typeof(result.get("allow")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["packet_allow_returns_one_key_envelope"] = result.size() == 1 and result.has("allow")

	# The result carries the allow key.
	proof["packet_allow_result_has_allow_key"] = result.has("allow")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = net_state.source_packet_allow_state()
	proof["packet_allow_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = net_state.source_packet_allow_state()
	proof["packet_allow_stateless_across_calls"] = third == result

	# The value is never null.
	proof["packet_allow_not_null"] = result.get("allow") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PacketAllowProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

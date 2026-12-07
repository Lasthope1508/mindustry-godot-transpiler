extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Packet.getPriority() (N2602):
	# Packet.getPriority() (Packet.java:35-37):
	#     public int getPriority(){
	#         return priorityNormal;
	#     }
	# priorityNormal is a public static final int
	# constant with value 1 (Packet.java:18). The
	# proof calls the pure function with no inputs
	# (no live tick, no game state) and pins the
	# constant 1 as a real int. TRAP (int, not
	# float): the Java int literal is a GD int
	# here -- the Streamable override returns the
	# different constant 2 and is pinned by its
	# own proof.

	# The value is exactly the constant 1.
	var result: Dictionary = net_state.source_packet_get_priority_state()
	proof["packet_get_priority_returns_1"] = result.get("priority") == 1

	# The result is a real int.
	proof["packet_get_priority_returns_int"] = typeof(result.get("priority")) == TYPE_INT

	# The value is an int, never a float.
	proof["packet_get_priority_is_int_not_float"] = typeof(result.get("priority")) != TYPE_FLOAT

	# The result carries exactly the one envelope key.
	proof["packet_get_priority_returns_one_key_envelope"] = result.size() == 1 and result.has("priority")

	# The result carries the priority key.
	proof["packet_get_priority_result_has_priority_key"] = result.has("priority")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = net_state.source_packet_get_priority_state()
	proof["packet_get_priority_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = net_state.source_packet_get_priority_state()
	proof["packet_get_priority_stateless_across_calls"] = third == result

	# The value is never null.
	proof["packet_get_priority_not_null"] = result.get("priority") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PacketGetPriorityProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.registerPacket(Prov<T>) (N2698): core/src/mindustry/net/Net.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var provs: Array = []
	var classes: Array = []
	var to_id: Dictionary = {}
	var r1: Dictionary = state.source_net_register_packet_state(provs, classes, to_id, "prov-a", "PacketA")
	proof["first_id_zero"] = r1.get("id") == 0
	var r2: Dictionary = state.source_net_register_packet_state(provs, classes, to_id, "prov-b", "PacketB")
	proof["second_id_one"] = r2.get("id") == 1
	proof["provs_appended"] = provs == ["prov-a", "prov-b"]
	proof["classes_appended"] = classes == ["PacketA", "PacketB"]
	proof["map_written"] = to_id.get("PacketA") == 0 and to_id.get("PacketB") == 1
	var r3: Dictionary = state.source_net_register_packet_state(provs, classes, to_id, "prov-a2", "PacketA")
	proof["duplicate_overwrites_map"] = r3.get("id") == 2 and to_id.get("PacketA") == 2
	proof["duplicate_still_appends"] = provs.size() == 3 and classes == ["PacketA", "PacketB", "PacketA"]
	proof["id_is_int"] = typeof(r1.get("id")) == TYPE_INT

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetRegisterPacketProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

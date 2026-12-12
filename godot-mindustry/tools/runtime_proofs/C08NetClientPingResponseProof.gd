extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s1: Dictionary = {"ping": 999, "connecting": true}
	var r1: Dictionary = state.source_net_client_ping_response_state(s1, 123)
	proof["ping_set"] = s1.get("ping") == 123
	proof["state_identity"] = is_same(r1.get("state"), s1)
	var s2: Dictionary = {"ping": 5}
	state.source_net_client_ping_response_state(s2, -30)
	proof["negative_elapsed"] = s2.get("ping") == -30
	var s3: Dictionary = {"ping": 5}
	state.source_net_client_ping_response_state(s3, 0)
	proof["zero_elapsed"] = s3.get("ping") == 0
	proof["other_keys_kept"] = s1.get("connecting") == true
	proof["overwrites_old"] = r1.get("ping") == 123 and s1.get("ping") != 999
	var s4: Dictionary = {}
	state.source_net_client_ping_response_state(s4, 1234567890123)
	proof["large_elapsed"] = s4.get("ping") == 1234567890123
	proof["returns_ping"] = r1.get("ping") == 123

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientPingResponseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

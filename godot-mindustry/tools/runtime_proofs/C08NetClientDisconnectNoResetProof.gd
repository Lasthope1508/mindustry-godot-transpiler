extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s1: Dictionary = {"quiet": false, "quiet_reset": false, "connecting": true, "timeout_time": 5.0}
	var r1: Dictionary = state.source_net_client_disconnect_no_reset_state(s1)
	proof["quiet_set"] = r1.get("quiet") == true and s1.get("quiet") == true
	proof["quiet_reset_set"] = r1.get("quiet_reset") == true and s1.get("quiet_reset") == true
	proof["disconnect_fired"] = r1.get("net_disconnect") == true
	proof["connecting_kept_true"] = s1.get("connecting") == true
	var s2: Dictionary = {"quiet": false, "quiet_reset": false, "connecting": false}
	state.source_net_client_disconnect_no_reset_state(s2)
	proof["connecting_kept_false"] = s2.get("connecting") == false
	proof["timeout_kept"] = s1.get("timeout_time") == 5.0
	proof["state_identity"] = is_same(r1.get("state"), s1)
	proof["extra_keys_kept"] = s1.has("timeout_time") and s1.has("connecting")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientDisconnectNoResetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

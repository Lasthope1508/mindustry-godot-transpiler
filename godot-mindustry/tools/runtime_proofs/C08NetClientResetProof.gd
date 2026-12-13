extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var removed: Array = [1, 2, 3]
	var s1: Dictionary = {"removed_ids": removed, "timeout_time": 9.5, "connecting": false, "quiet_reset": true, "quiet": true, "last_sent": 44, "last_snapshot_timestamp": 123, "ping": 7}
	var r1: Dictionary = state.source_net_client_reset_state(s1)
	proof["ops_order"] = r1.get("ops").size() == 3 and r1.get("ops")[0][0] == "set_client_loaded" and r1.get("ops")[1][0] == "groups_clear" and r1.get("ops")[2][0] == "chatfrag_clear_messages"
	proof["fields_reset"] = s1.get("timeout_time") == 0.0 and s1.get("last_sent") == 0 and s1.get("last_snapshot_timestamp") == 0
	proof["removed_cleared_in_place"] = removed.is_empty() and is_same(r1.get("removed_ids"), removed)
	proof["client_loaded_false"] = r1.get("ops")[0][1] == false
	proof["connecting_true"] = s1.get("connecting") == true
	proof["quiet_flags_cleared"] = s1.get("quiet_reset") == false and s1.get("quiet") == false
	proof["state_identity"] = is_same(r1.get("state"), s1)
	proof["other_fields_kept"] = s1.get("ping") == 7

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientResetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

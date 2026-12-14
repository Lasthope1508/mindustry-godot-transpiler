extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var removed: Array = [3, 7]
	var alias: Array = removed
	var r: Dictionary = state.source_net_client_world_data_begin_state(removed, false)
	proof["world_data_begin_removed_cleared"] = removed.is_empty() and alias.is_empty()
	proof["world_data_begin_removed_identity"] = is_same(r.get("removed_ids"), removed)
	proof["world_data_begin_connecting_true"] = r.get("connecting") == true
	var ops: Array = r.get("ops", [])
	proof["world_data_begin_ops_order"] = ops.size() == 7 and ops[0] == ["groups_clear"] and ops[1] == ["removed_clear"] and ops[2] == ["logic_reset"] and ops[3] == ["connecting", true]
	proof["world_data_begin_client_loaded_false"] = ops[4] == ["set_client_loaded", false]
	proof["world_data_begin_loadfrag_key"] = ops[5] == ["loadfrag_show", "@connecting.establish"] and ops[6] == ["loadfrag_set_button"]
	proof["world_data_begin_button_action"] = r.get("button_action") == ["loadfrag_hide", "disconnect_quietly"]
	var empty: Dictionary = state.source_net_client_world_data_begin_state([], true)
	proof["world_data_begin_empty_removed"] = empty.get("removed_ids", [1]).is_empty() and empty.get("connecting") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientWorldDataBeginProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

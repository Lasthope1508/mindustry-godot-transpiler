extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player := {"name": "me"}
	var a := {"name": "a", "is_local": false, "con_present": true, "con_connected": true}
	var local := {"name": "local", "is_local": true, "con_present": true, "con_connected": true}
	var noc := {"name": "noc", "is_local": false, "con_present": false, "con_connected": false}
	var plans := {"id": 7}
	var r: Dictionary = state.source_net_server_client_plan_snapshot_send_state(player, 3, plans, [player, a, local, noc])
	proof["net_server_client_plan_snapshot_send_ops"] = r.get("ops") == [["client_plan_snapshot_received", "a", "me", 3, plans]] and is_same(r.get("ops", [[null]])[0][4], plans)
	proof["net_server_client_plan_snapshot_send_self_skip"] = not r.get("recipients", []).has("me")
	proof["net_server_client_plan_snapshot_send_local_skip"] = not r.get("recipients", []).has("local")
	proof["net_server_client_plan_snapshot_send_con_skip"] = not r.get("recipients", []).has("noc")
	proof["net_server_client_plan_snapshot_send_recipients"] = r.get("recipients") == ["a"]
	proof["net_server_client_plan_snapshot_send_keys"] = r.keys() == ["ops", "recipients"]
	proof["net_server_client_plan_snapshot_send_repeatable"] = state.source_net_server_client_plan_snapshot_send_state(player, 3, plans, [player, a, local, noc]).get("recipients") == r.get("recipients")
	proof["net_server_client_plan_snapshot_send_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerClientPlanSnapshotSendProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

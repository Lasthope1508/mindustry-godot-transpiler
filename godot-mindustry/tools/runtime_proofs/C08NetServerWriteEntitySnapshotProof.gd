extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _call(fps: int, teams: Array, entities: Array) -> Dictionary:
	return state.source_net_server_write_entity_snapshot_state("player", fps, teams, 12.5, 4, 9, false, false, 777, 111, 222, 42, entities, 5)


func _team(id: int, cores: int) -> Dictionary:
	return {"team_id": id, "cores": cores, "items": "items-" + str(id)}


func _entity(id: int, hidden: bool, size: int) -> Dictionary:
	return {"id": id, "class_id": 300, "hidden": hidden, "sync_size": size}


func _ready() -> void:
	var proof: Dictionary = {}
	var base := _call(60, [_team(1, 2), _team(2, 0), _team(3, 1)], [_entity(10, false, 100)])
	proof["entity_snapshot_tps_active"] = base.get("tps") == 60 and base.get("active_teams") == 2 and base.get("ops")[1] == ["write_byte", 2]
	var capped := _call(1000, [], [])
	var negative := _call(-1, [], [])
	proof["entity_snapshot_tps_byte"] = capped.get("tps") == -1 and negative.get("tps") == -1
	proof["entity_snapshot_team_items"] = base.get("ops").has(["write_byte", 1]) and base.get("ops").has(["items_write", "items-1"]) and base.get("ops").has(["items_write", "items-3"]) and not base.get("ops").has(["items_write", "items-2"])
	proof["entity_snapshot_state_call"] = base.get("ops").has(["state_snapshot", "player", 12.5, 4, 9, false, false, 777, 60, 111, 222, 42])
	var hidden := _call(60, [], [_entity(10, true, 0), _entity(11, false, 50), _entity(12, true, 0)])
	proof["entity_snapshot_hidden"] = hidden.get("hidden_ids") == [10, 12] and hidden.get("ops").has(["hidden_snapshot", "player", [10, 12]]) and not hidden.get("ops").has(["before_write", 10])
	proof["entity_snapshot_entity_write"] = hidden.get("ops").has(["write_int", 11]) and hidden.get("ops").has(["write_byte", 44]) and hidden.get("ops").has(["before_write", 11]) and hidden.get("ops").has(["entity_snapshot", "player", 1, 50])
	var split := _call(60, [], [_entity(1, false, 801), _entity(2, false, 10)])
	proof["entity_snapshot_split"] = split.get("ops").has(["entity_snapshot", "player", 1, 801]) and split.get("ops").has(["entity_snapshot", "player", 1, 10]) and split.get("sent") == 0
	var none := _call(60, [], [])
	proof["entity_snapshot_empty"] = none.get("hidden_ids").is_empty() and none.get("snapshots_sent") == 6 and not none.get("ops").has(["hidden_snapshot", "player", []])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerWriteEntitySnapshotProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

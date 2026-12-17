extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _build(pos: int, size: int) -> Dictionary:
	return {"pos": pos, "block_id": 7, "sync_size": size}


func _ready() -> void:
	var proof: Dictionary = {}
	var empty := state.source_net_server_write_block_snapshots_state([])
	proof["block_snapshots_empty"] = empty.get("ops") == [["sync_stream_reset"]] and empty.get("snapshots") == 0 and empty.get("sent") == 0
	var one := state.source_net_server_write_block_snapshots_state([{"team": "sharded", "builds": [_build(11, 100)]}])
	proof["block_snapshots_single_flush"] = one.get("ops")[1] == ["write_int", 11] and one.get("ops")[2] == ["write_short", 7] and one.get("ops")[3] == ["write_sync", 11] and one.get("ops")[5] == ["block_snapshot", 1, 100] and one.get("snapshots") == 1 and one.get("sent") == 0
	var exact := state.source_net_server_write_block_snapshots_state([{"team": "sharded", "builds": [_build(1, 800), _build(2, 801)]}])
	proof["block_snapshots_size_boundary"] = exact.get("ops").has(["block_snapshot", 2, 801]) and exact.get("snapshots") == 1
	var split := state.source_net_server_write_block_snapshots_state([{"team": "sharded", "builds": [_build(1, 900), _build(2, 50)]}])
	proof["block_snapshots_split"] = split.get("ops").has(["block_snapshot", 1, 900]) and split.get("ops").has(["block_snapshot", 1, 50]) and split.get("snapshots") == 2
	var last_flush := state.source_net_server_write_block_snapshots_state([{"team": "sharded", "builds": [_build(1, 900)]}])
	proof["block_snapshots_last_flush_no_tail"] = last_flush.get("snapshots") == 1 and last_flush.get("sent") == 0 and last_flush.get("ops").size() == 7
	var two_teams := state.source_net_server_write_block_snapshots_state([{"team": "sharded", "builds": [_build(1, 10)]}, {"team": "crux", "builds": [_build(2, 20), _build(3, 30)]}])
	proof["block_snapshots_team_order"] = two_teams.get("builds_written") == 3 and two_teams.get("ops").has(["block_snapshot", 3, 30])
	var no_builds := state.source_net_server_write_block_snapshots_state([{"team": "sharded", "builds": []}])
	proof["block_snapshots_no_builds"] = no_builds.get("snapshots") == 0 and no_builds.get("ops").size() == 1
	var many: Array = []
	for i in range(32768):
		many.append(_build(i, 10))
	var wrapped := state.source_net_server_write_block_snapshots_state([{"team": "sharded", "builds": many}])
	proof["block_snapshots_sent_short_wrap"] = wrapped.get("sent") == -32768 and wrapped.get("snapshots") == 0 and wrapped.get("builds_written") == 32768
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerWriteBlockSnapshotsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

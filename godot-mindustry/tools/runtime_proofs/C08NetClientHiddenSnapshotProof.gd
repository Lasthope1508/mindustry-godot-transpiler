extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var e1: Dictionary = {"id": 10}
	var e2: Dictionary = {"id": 30}
	var r1: Dictionary = state.source_net_client_hidden_snapshot_state([10, 20, 30], [e1, null, e2])
	proof["ops_visited_order"] = r1.get("ops").size() == 2 and r1.get("ops")[0][2] == 10 and r1.get("ops")[1][2] == 30
	proof["misses_skipped"] = r1.get("handled_ids") == [10, 30]
	var r2: Dictionary = state.source_net_client_hidden_snapshot_state([], [])
	proof["empty_ids"] = r2.get("ops").is_empty() and r2.get("visited_ids").is_empty()
	var r3: Dictionary = state.source_net_client_hidden_snapshot_state([1, 2], [null, null])
	proof["all_miss"] = r3.get("ops").is_empty() and r3.get("visited_ids") == [1, 2]
	var r4: Dictionary = state.source_net_client_hidden_snapshot_state([10, 10], [e1, e1])
	proof["duplicates_kept"] = r4.get("ops").size() == 2 and r4.get("handled_ids") == [10, 10]
	proof["identity_kept"] = is_same(r1.get("ops")[0][1], e1) and is_same(r1.get("ops")[1][1], e2)
	proof["visited_all"] = r1.get("visited_ids") == [10, 20, 30]
	proof["handled_subset"] = r1.get("handled_ids").size() == 2 and r3.get("handled_ids").is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientHiddenSnapshotProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

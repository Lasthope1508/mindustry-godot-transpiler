extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _call(begun: bool, determining: bool, receiving: bool, connected: bool, ids: Array, throws: bool) -> Dictionary:
	return state.source_net_server_request_assets_state("player", begun, determining, receiving, connected, ids, ["a0", "a1", "a2"], "1.5 KB", "Bob", "5.6.7.8", "u-bob", throws)


func _ready() -> void:
	var proof: Dictionary = {}
	var guard := _call(false, true, false, false, [0], false)
	proof["request_assets_guard_not_begun"] = not guard.get("requested") and guard.get("determining_assets") and not guard.get("receiving_assets") and guard.get("ops").is_empty()
	var guard2 := _call(true, false, false, false, [0], false)
	var guard3 := _call(true, true, true, false, [0], false)
	var guard4 := _call(true, true, false, true, [0], false)
	proof["request_assets_guard_flags"] = not guard2.get("requested") and not guard3.get("requested") and guard3.get("receiving_assets") and not guard4.get("requested")
	var empty := _call(true, true, false, false, [], false)
	proof["request_assets_empty_sends_world"] = empty.get("requested") and not empty.get("determining_assets") and not empty.get("receiving_assets") and empty.get("ops") == [["send_world_data", "player"]]
	var picked := _call(true, true, false, false, [2, -1, 0, 3, 2], false)
	proof["request_assets_id_filter"] = picked.get("res") == ["a2", "a0", "a2"] and picked.get("receiving_assets") and not picked.get("determining_assets")
	proof["request_assets_async_ops"] = picked.get("ops")[0] == ["submit_async"] and picked.get("ops")[1][0] == "write_assets" and picked.get("ops")[1][2] == ["a2", "a0", "a2"] and picked.get("ops")[2][0] == "debug" and picked.get("ops")[2][2] == "1.5 KB" and picked.get("ops")[3][0] == "send_stream_async"
	var thrown := _call(true, true, false, false, [1], true)
	proof["request_assets_write_throws"] = thrown.get("ops").size() == 3 and thrown.get("ops")[2] == ["log_err"] and thrown.get("receiving_assets")
	var bounds := _call(true, true, false, false, [-32768, 32767], false)
	proof["request_assets_id_bounds"] = bounds.get("res").is_empty() and bounds.get("requested")
	var single := _call(true, true, false, false, [1], false)
	proof["request_assets_single"] = single.get("res") == ["a1"] and single.get("ops")[3][1] == "AssetStream"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerRequestAssetsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

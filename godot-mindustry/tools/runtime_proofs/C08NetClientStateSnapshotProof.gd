extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var s0: Dictionary = {"wave": 3, "is_menu": false}
	var t0: Array = [{"team": 1, "has_cores": true, "core": "core1"}, {"team": 2, "has_cores": false, "core": null}]
	var r0: Dictionary = state.source_net_client_state_snapshot_state(s0, 12.5, 5, 9, true, false, 777, -1, 111, 222, PackedByteArray([3]), t0, null)
	proof["ss_wave_up_fires_event"] = r0.get("ops").has(["fire_wave_event"]) and s0.get("wave") == 5 and s0.get("enemies") == 9 and s0.get("wavetime") == 12.5
	var s1: Dictionary = {"wave": 8, "is_menu": false}
	var r1: Dictionary = state.source_net_client_state_snapshot_state(s1, 1.0, 4, 0, false, true, 1, 60, 1, 2, PackedByteArray([]), [], null)
	proof["ss_wave_down_no_event_overwrites"] = not r1.get("ops").has(["fire_wave_event"]) and s1.get("wave") == 4 and s1.get("game_over") == true
	var s2: Dictionary = {"wave": 1, "is_menu": true}
	var r2: Dictionary = state.source_net_client_state_snapshot_state(s2, 1.0, 1, 0, true, false, 1, 60, 1, 2, PackedByteArray([]), [], null)
	proof["ss_menu_skips_set_state"] = not r2.get("ops").has(["set_state", "paused"]) and not r2.get("ops").has(["set_state", "playing"])
	proof["ss_tps_unsigned"] = s0.get("server_tps") == 255
	proof["ss_seeds_and_seconds"] = r0.get("ops").has(["set_rand_seed0", 111]) and r0.get("ops").has(["set_rand_seed1", 222]) and r0.get("ops").has(["update_net_seconds", 777])
	proof["ss_core_items_read"] = r0.get("ops").has(["core_items_read", "core1"])
	proof["ss_empty_cores_throwaway_read"] = r0.get("ops").has(["throwaway_item_module_read"])
	var s3: Dictionary = {"wave": 1, "is_menu": false}
	var r3: Dictionary = state.source_net_client_state_snapshot_state(s3, 2.0, 2, 3, false, false, 5, 60, 9, 9, PackedByteArray([1]), t0, "io")
	proof["ss_io_error_wrapped_state_kept"] = r3.get("throws") == true and r3.get("error") == "io" and s3.get("wave") == 2 and not r3.get("ops").has(["core_items_read", "core1"])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientStateSnapshotProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

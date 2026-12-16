extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s0: Dictionary = {"closing": false, "pvp_auto_paused": false}
	var r0: Dictionary = state.source_net_server_update_state(s0, false, true, true, false, false, false, false, false)
	proof["su_menu_closing_task"] = r0.get("ops") == [["loadfrag_show", "@server.closing"], ["run_task", 5.0, [["net_close_server"], ["loadfrag_hide"], ["set_closing", false]]]] and s0.get("closing") == true
	var s1: Dictionary = {"closing": true, "pvp_auto_paused": false}
	var r1: Dictionary = state.source_net_server_update_state(s1, false, true, true, false, false, false, false, false)
	proof["su_closing_already_no_retrigger"] = r1.get("ops").is_empty() and s1.get("closing") == true
	var s2: Dictionary = {"closing": false, "pvp_auto_paused": false}
	var r2: Dictionary = state.source_net_server_update_state(s2, true, true, true, false, false, false, false, false)
	proof["su_headless_no_closing"] = r2.get("ops").is_empty() and s2.get("closing") == false
	var s3: Dictionary = {"closing": false, "pvp_auto_paused": false}
	var r3: Dictionary = state.source_net_server_update_state(s3, false, true, false, true, true, true, true, false)
	proof["su_pvp_waiting_pauses"] = r3.get("ops") == [["set_state", "paused"], ["sync"]] and s3.get("pvp_auto_paused") == true and r3.get("waiting_checked") == true
	var s4: Dictionary = {"closing": false, "pvp_auto_paused": true}
	var r4: Dictionary = state.source_net_server_update_state(s4, false, true, false, true, true, true, false, true)
	proof["su_pvp_resume_when_flagged"] = r4.get("ops") == [["set_state", "playing"], ["sync"]] and s4.get("pvp_auto_paused") == false
	var s5: Dictionary = {"closing": false, "pvp_auto_paused": false}
	var r5: Dictionary = state.source_net_server_update_state(s5, false, true, false, true, true, true, false, true)
	proof["su_pvp_no_resume_unflagged"] = r5.get("ops") == [["sync"]]
	var s6: Dictionary = {"closing": false, "pvp_auto_paused": true}
	var r6: Dictionary = state.source_net_server_update_state(s6, false, true, false, true, true, true, true, true)
	proof["su_waiting_equals_paused_no_set"] = r6.get("ops") == [["sync"]] and s6.get("pvp_auto_paused") == true
	var s7: Dictionary = {"closing": false, "pvp_auto_paused": false}
	var r7: Dictionary = state.source_net_server_update_state(s7, false, true, false, true, false, true, true, false)
	proof["su_non_pvp_syncs_unchecked"] = r7.get("ops") == [["sync"]] and r7.get("waiting_checked") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

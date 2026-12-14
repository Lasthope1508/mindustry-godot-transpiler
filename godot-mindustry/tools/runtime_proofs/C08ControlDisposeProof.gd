extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var err: Dictionary = {"msg": "io"}
	var full: Dictionary = state.source_control_dispose_state(true, true, true, false, false, false, "slot.msav", false, null, ["m1", "m2"])
	proof["control_dispose_full_save"] = full.get("saved") == true and full.get("guard_evaluated") == 6 and full.get("ops", []).slice(0, 3) == [["save", "slot.msav"], ["force_save"], ["log_info", "Saved on exit."]]
	var no_saves: Dictionary = state.source_control_dispose_state(false, true, true, false, false, false, "slot.msav", false, null, [])
	proof["control_dispose_guard_short_circuit"] = no_saves.get("guard_evaluated") == 1 and no_saves.get("saved") == false
	var netc: Dictionary = state.source_control_dispose_state(true, true, true, true, false, false, "slot.msav", false, null, [])
	proof["control_dispose_net_client_blocks"] = netc.get("guard_evaluated") == 4 and netc.get("saved") == false and netc.get("ops") == [["net_dispose"]]
	var menu: Dictionary = state.source_control_dispose_state(true, true, true, false, true, false, "slot.msav", false, null, [])
	proof["control_dispose_menu_blocks"] = menu.get("guard_evaluated") == 5 and menu.get("saved") == false
	var thrown: Dictionary = state.source_control_dispose_state(true, true, true, false, false, false, "slot.msav", true, err, ["m1"])
	proof["control_dispose_save_throw_skips_force"] = thrown.get("saved") == false and thrown.get("ops", []).slice(0, 2) == [["save", "slot.msav"], ["log_err", err]]
	var dup: Dictionary = state.source_control_dispose_state(false, false, false, false, false, false, null, false, null, ["m1", "m1", "m2"])
	proof["control_dispose_music_order_duplicates"] = dup.get("music_stopped") == ["m1", "m1", "m2"]
	proof["control_dispose_net_dispose_last"] = full.get("ops", []).back() == ["net_dispose"] and dup.get("ops", []).back() == ["net_dispose"]
	proof["control_dispose_no_music"] = no_saves.get("music_stopped", [1]).is_empty() and no_saves.get("ops") == [["net_dispose"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlDisposeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceGameLoopRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var with_server: Dictionary = state.source_logic_dispose_state(true)
	proof["logic_dispose_with_server_ops"] = with_server.get("ops") == [["admins_force_save"], ["settings_manual_save"]]
	proof["logic_dispose_with_server_flag"] = with_server.get("admins_saved") == true
	var without: Dictionary = state.source_logic_dispose_state(false)
	proof["logic_dispose_without_server_ops"] = without.get("ops") == [["settings_manual_save"]]
	proof["logic_dispose_without_server_flag"] = without.get("admins_saved") == false
	proof["logic_dispose_manual_save_last"] = with_server.get("ops", []).back() == ["settings_manual_save"] and without.get("ops", []).back() == ["settings_manual_save"]
	proof["logic_dispose_manual_save_always"] = with_server.get("ops", []).has(["settings_manual_save"]) and without.get("ops", []).has(["settings_manual_save"])
	proof["logic_dispose_ops_count_with"] = with_server.get("ops", []).size() == 2
	proof["logic_dispose_ops_count_without"] = without.get("ops", []).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LogicDisposeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

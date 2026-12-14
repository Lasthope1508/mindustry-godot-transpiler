extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_mods_load_icons_state(["alpha", "beta", "alpha"])
	proof["mods_load_icons_ops"] = r.get("ops") == [["load_icon", "alpha"], ["load_icon", "beta"], ["load_icon", "alpha"]]
	proof["mods_load_icons_loaded"] = r.get("loaded") == ["alpha", "beta", "alpha"]
	var r2: Dictionary = state.source_mods_load_icons_state([])
	proof["mods_load_icons_empty"] = r2.get("ops") == [] and r2.get("loaded") == []
	proof["mods_load_icons_order_kept"] = r.get("ops", [])[1][1] == "beta"
	proof["mods_load_icons_keys"] = r.keys() == ["ops", "loaded"]
	proof["mods_load_icons_repeatable"] = state.source_mods_load_icons_state(["alpha", "beta", "alpha"]).get("ops") == r.get("ops")
	proof["mods_load_icons_op_count"] = r.get("ops", []).size() == 3
	proof["mods_load_icons_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsLoadIconsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

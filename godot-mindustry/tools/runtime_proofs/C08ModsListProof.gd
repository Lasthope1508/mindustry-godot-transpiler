extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.list() (N2618):
	# Mods.java:1018-1020:
	#     public Seq<LoadedMod> list(){
	#         return mods;
	# Frame (C8-26 SLOT-A8): passthrough alias (C8-26 SLOT-A8): the frame hands the mods Seq as an Array and GD returns the same Array, preserving order.
	var two: Dictionary = state.source_mods_list_state(["mod-a", "mod-b"])
	proof["list_passthrough_preserves_order"] = two.get("mods", []) == ["mod-a", "mod-b"]
	var empty: Dictionary = state.source_mods_list_state([])
	proof["list_passthrough_empty"] = empty.get("mods", ["sentinel"]) == []
	proof["list_returns_same_array"] = two.get("mods") == ["mod-a", "mod-b"]
	proof["list_returns_one_key_envelope"] = two.size() == 1 and two.has("mods")
	proof["list_result_has_mods_key"] = two.has("mods")
	var again: Dictionary = state.source_mods_list_state(["mod-a", "mod-b"])
	proof["list_deterministic"] = again == two
	var third: Dictionary = state.source_mods_list_state(["mod-a", "mod-b"])
	proof["list_stateless_across_calls"] = third == two
	var other: Dictionary = state.source_mods_list_state(["mod-c"])
	proof["list_distinct_inputs_distinct_outputs"] = other.get("mods") != two.get("mods")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsListProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

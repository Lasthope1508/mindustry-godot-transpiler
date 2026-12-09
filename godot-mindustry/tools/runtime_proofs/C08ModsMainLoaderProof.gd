extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.mainLoader() (N2618):
	# Mods.java:59-61:
	#     public ClassLoader mainLoader(){
	#         return mainLoader;
	# Frame (C8-26 SLOT-A8): passthrough identity (C8-26 SLOT-A8): ClassLoader is not modeled, so the frame hands the mainLoader field through as-is and the GD function returns it unchanged.
	var by_string: Dictionary = state.source_mods_main_loader_state("loader-a")
	proof["main_loader_passthrough_string"] = by_string.get("main_loader", null) == "loader-a"
	var by_null: Dictionary = state.source_mods_main_loader_state(null)
	proof["main_loader_passthrough_null"] = by_null.get("main_loader", "sentinel") == null
	var by_int: Dictionary = state.source_mods_main_loader_state(42)
	proof["main_loader_passthrough_int"] = by_int.get("main_loader", 0) == 42
	proof["main_loader_returns_one_key_envelope"] = by_string.size() == 1 and by_string.has("main_loader")
	proof["main_loader_result_has_main_loader_key"] = by_string.has("main_loader")
	var again: Dictionary = state.source_mods_main_loader_state("loader-a")
	proof["main_loader_deterministic"] = again == by_string
	var third: Dictionary = state.source_mods_main_loader_state("loader-a")
	proof["main_loader_stateless_across_calls"] = third == by_string
	var other: Dictionary = state.source_mods_main_loader_state("loader-b")
	proof["main_loader_distinct_inputs_distinct_outputs"] = other.get("main_loader") != by_string.get("main_loader")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsMainLoaderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

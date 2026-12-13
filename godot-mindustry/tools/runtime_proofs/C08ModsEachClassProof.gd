extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.eachClass(Cons<Mod>) (N2754): mods arrive in orderedMods order; GD visits only non-null mains and delegates each visit to the same-slice contextRun sibling, stopping at the first wrapped throw with the visited prefix kept.
	var m0: Dictionary = {"id": "m0"}
	var m1: Dictionary = {"id": "m1"}
	var mods: Array = [
		{"name": "alpha", "meta_name": "alpha", "main": m0, "cons_throws": false},
		{"name": "beta", "meta_name": "beta", "main": null, "cons_throws": false},
		{"name": "gamma", "meta_name": "gamma", "main": m1, "cons_throws": false},
	]
	var r0: Dictionary = state.source_mods_each_class_state(mods)
	proof["each_class_visits_mains"] = r0.get("visited").size() == 2
	proof["each_class_skips_null_main"] = is_same(r0.get("visited")[0], m0) and is_same(r0.get("visited")[1], m1)
	proof["each_class_order_preserved"] = is_same(r0.get("visited")[0], m0)
	var r1: Dictionary = state.source_mods_each_class_state([
		{"name": "alpha", "meta_name": "alpha", "main": m0, "cons_throws": false},
		{"name": "gamma", "meta_name": "gamma", "main": m1, "cons_throws": true},
		{"name": "delta", "meta_name": "delta", "main": m0, "cons_throws": false},
	])
	proof["each_class_throw_stops"] = r1.get("throws") == true and r1.get("visited").size() == 2
	proof["each_class_throw_message"] = r1.get("message") == "Error loading mod gamma"
	proof["each_class_empty_mods"] = state.source_mods_each_class_state([]).get("visited") == []
	proof["each_class_all_null_main"] = state.source_mods_each_class_state([{"name": "beta", "meta_name": "beta", "main": null, "cons_throws": false}]).get("visited") == []
	proof["each_class_no_throw_message_null"] = r0.get("throws") == false and r0.get("message") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsEachClassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

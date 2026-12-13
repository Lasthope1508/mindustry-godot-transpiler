extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.eachEnabled(Cons<LoadedMod>) (N2754): mods arrive in orderedMods order; GD filters through the already-ported LoadedMod.enabled sibling (enabled and contentErrors) preserving order.
	var mods: Array = [
		{"name": "alpha", "state": "enabled"},
		{"name": "beta", "state": "disabled"},
		{"name": "gamma", "state": "contentErrors"},
		{"name": "delta", "state": "missingDependencies"},
	]
	var r0: Dictionary = state.source_mods_each_enabled_state(mods)
	proof["each_enabled_visits_enabled"] = r0.get("visited") == ["alpha", "gamma"]
	proof["each_enabled_content_errors_included"] = r0.get("visited").has("gamma")
	proof["each_enabled_skips_others"] = not r0.get("visited").has("beta") and not r0.get("visited").has("delta")
	proof["each_enabled_order_preserved"] = r0.get("visited")[0] == "alpha" and r0.get("visited")[1] == "gamma"
	proof["each_enabled_empty_mods"] = state.source_mods_each_enabled_state([]).get("visited") == []
	proof["each_enabled_none_enabled"] = state.source_mods_each_enabled_state([{"name": "beta", "state": "disabled"}]).get("visited") == []
	proof["each_enabled_all_enabled"] = state.source_mods_each_enabled_state([{"name": "a", "state": "enabled"}, {"name": "b", "state": "contentErrors"}]).get("visited") == ["a", "b"]
	proof["each_enabled_duplicates_kept"] = state.source_mods_each_enabled_state([{"name": "a", "state": "enabled"}, {"name": "a", "state": "enabled"}]).get("visited") == ["a", "a"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsEachEnabledProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.setEnabled(LoadedMod, boolean) (N2754): enabled() is read through the already-ported LoadedMod.enabled sibling (contentErrors counts as enabled); on change GD builds the mod-<name>-enabled settings key, sets state before sorting, emits update ops for every mod, and delegates sortMods to its already-ported sibling with the target ordinal updated first.
	var mods: Array = [{"name": "alpha", "state_ordinal": 6}, {"name": "beta", "state_ordinal": 0}]
	var r0: Dictionary = state.source_mods_set_enabled_state("alpha", "disabled", true, mods)
	proof["set_enabled_enable_change"] = r0.get("changed") == true and r0.get("state") == "enabled" and r0.get("requires_reload") == true
	var r1: Dictionary = state.source_mods_set_enabled_state("beta", "enabled", false, mods)
	proof["set_enabled_disable_change"] = r1.get("changed") == true and r1.get("state") == "disabled"
	var r2: Dictionary = state.source_mods_set_enabled_state("beta", "enabled", true, mods)
	proof["set_enabled_no_change_no_ops"] = r2.get("changed") == false and r2.get("ops") == [] and r2.get("state") == "enabled"
	var r3: Dictionary = state.source_mods_set_enabled_state("beta", "contentErrors", true, mods)
	proof["set_enabled_content_errors_counts_enabled"] = r3.get("changed") == false and r3.get("state") == "contentErrors"
	proof["set_enabled_settings_key_built"] = r0.get("ops")[0] == ["put", "mod-alpha-enabled", true]
	proof["set_enabled_update_ops_all_mods"] = r0.get("ops").has(["update_dependencies", "alpha"]) and r0.get("ops").has(["update_dependencies", "beta"])
	proof["set_enabled_sorted_after_state"] = r0.get("sorted_mods")[0].get("name") == "alpha" and r0.get("sorted_mods")[1].get("name") == "beta"
	proof["set_enabled_no_change_sorted_null"] = r2.get("sorted_mods") == null and r2.get("requires_reload") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsSetEnabledProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

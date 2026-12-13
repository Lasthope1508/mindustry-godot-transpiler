extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.getScripts() (N2754): scripts field and platform.createScripts() result arrive as descriptors; GD applies the lazy-create null branch with identity passthrough.
	var created: Dictionary = {"id": "new"}
	var existing: Dictionary = {"id": "old"}
	var r0: Dictionary = state.source_mods_get_scripts_state(null, created)
	proof["get_scripts_lazy_creates"] = is_same(r0.get("scripts"), created)
	proof["get_scripts_created_flag"] = r0.get("created") == true
	var r1: Dictionary = state.source_mods_get_scripts_state(existing, created)
	proof["get_scripts_existing_kept"] = is_same(r1.get("scripts"), existing)
	proof["get_scripts_existing_not_created"] = r1.get("created") == false
	proof["get_scripts_identity_existing"] = is_same(r1.get("scripts"), existing) and not is_same(r1.get("scripts"), created)
	proof["get_scripts_identity_created"] = is_same(r0.get("scripts"), created)
	proof["get_scripts_null_created_passthrough"] = state.source_mods_get_scripts_state(null, null).get("scripts") == null
	proof["get_scripts_repeat_same"] = state.source_mods_get_scripts_state(existing, created).get("scripts") == existing

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsGetScriptsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

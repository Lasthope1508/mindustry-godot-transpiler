extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

func _ready() -> void:
	var proof: Dictionary = {}
	var unloaded := {"modified": true, "loaded": false, "player_info": {"u": {"id": "u"}}}
	var r0: Dictionary = state.source_administration_force_save_state(unloaded)
	proof["guard_requires_modified_and_loaded"] = r0.get("persisted") == false
	proof["unloaded_preserves_modified"] = unloaded.get("modified") == true
	var loaded := {"modified": true, "loaded": true, "player_info": {"u": {"id": "u"}}, "kicked_ips": {}, "banned_ips": [], "whitelist": [], "subnet_bans": [], "banned_names": []}
	var r1: Dictionary = state.source_administration_force_save_state(loaded)
	proof["persisted_resets_modified"] = r1.get("persisted") == true and loaded.get("modified") == false
	proof["state_identity"] = is_same(r1.get("state"), loaded)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationForceSaveProof", proof)
	if "--headless" in OS.get_cmdline_args(): get_tree().quit(proof_state.exit_code(proof))

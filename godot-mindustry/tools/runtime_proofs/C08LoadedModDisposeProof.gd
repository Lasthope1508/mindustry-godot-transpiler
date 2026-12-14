extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tex: Dictionary = {"tex": "icon"}
	var r: Dictionary = state.source_loaded_mod_dispose_state(tex)
	proof["loaded_mod_dispose_ops"] = r.get("ops") == [["icon_texture_dispose"]]
	proof["loaded_mod_dispose_nulled"] = r.get("icon_texture") == null
	proof["loaded_mod_dispose_flag"] = r.get("disposed") == true
	var none: Dictionary = state.source_loaded_mod_dispose_state(null)
	proof["loaded_mod_dispose_null_noop"] = none.get("ops", [1]).is_empty() and none.get("disposed") == false
	proof["loaded_mod_dispose_null_stays_null"] = none.get("icon_texture") == null
	var r2: Dictionary = state.source_loaded_mod_dispose_state("icon-token")
	proof["loaded_mod_dispose_token"] = r2.get("disposed") == true and r2.get("ops", []).size() == 1
	proof["loaded_mod_dispose_single_op"] = r.get("ops", []).size() == 1
	proof["loaded_mod_dispose_keys"] = r.keys().size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModDisposeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

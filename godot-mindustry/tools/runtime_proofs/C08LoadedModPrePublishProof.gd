extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.prePublish() (N2757, core/src/mindustry/mod/Mods.java)
	var folder: Dictionary = state.source_loaded_mod_pre_publish_state(false, true)
	proof["loaded_mod_pre_publish_folder_missing_result"] = folder.get("result") == false
	proof["loaded_mod_pre_publish_folder_missing_key"] = folder.get("ops")[0].get("key") == "@mod.folder.missing"
	proof["loaded_mod_pre_publish_preview_not_evaluated"] = folder.get("preview_evaluated") == false
	var preview: Dictionary = state.source_loaded_mod_pre_publish_state(true, false)
	proof["loaded_mod_pre_publish_preview_missing_result"] = preview.get("result") == false
	proof["loaded_mod_pre_publish_preview_missing_key"] = preview.get("ops")[0].get("key") == "@mod.preview.missing"
	proof["loaded_mod_pre_publish_preview_evaluated"] = preview.get("preview_evaluated") == true
	var ok: Dictionary = state.source_loaded_mod_pre_publish_state(true, true)
	proof["loaded_mod_pre_publish_ok_result"] = ok.get("result") == true
	proof["loaded_mod_pre_publish_ok_no_ops"] = ok.get("ops").is_empty() and ok.get("preview_evaluated") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModPrePublishProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

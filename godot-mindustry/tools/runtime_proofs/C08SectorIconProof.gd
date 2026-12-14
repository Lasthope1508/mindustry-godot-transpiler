extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cui: Dictionary = {"id": 1}
	var pui: Dictionary = {"id": 2}
	var large: Dictionary = {"id": 3}
	var content: Dictionary = {"ui_icon": cui}
	var preset: Dictionary = {"require_unlock": true, "unlocked": true, "ui_icon": pui, "ui_icon_found": true}
	var r1: Dictionary = state.source_sector_icon_state(content, "sword", preset, large)
	proof["sector_icon_content_wins"] = is_same(r1.get("icon"), cui) and r1.get("branch") == "content"
	var r2: Dictionary = state.source_sector_icon_state(null, null, preset, large)
	proof["sector_icon_preset_branch"] = is_same(r2.get("icon"), pui) and r2.get("branch") == "preset"
	var locked: Dictionary = {"require_unlock": true, "unlocked": false, "ui_icon": pui, "ui_icon_found": true}
	proof["sector_icon_preset_locked_none"] = state.source_sector_icon_state(null, null, locked, large).get("icon") == null
	var notfound: Dictionary = {"require_unlock": true, "unlocked": true, "ui_icon": pui, "ui_icon_found": false}
	proof["sector_icon_preset_not_found_none"] = state.source_sector_icon_state(null, null, notfound, large).get("branch") == "none"
	proof["sector_icon_no_preset_none"] = state.source_sector_icon_state(null, null, null, large).get("icon") == null
	var r3: Dictionary = state.source_sector_icon_state(null, "sword", preset, large)
	proof["sector_icon_large_branch"] = is_same(r3.get("icon"), large) and r3.get("branch") == "large"
	var free: Dictionary = {"require_unlock": false, "unlocked": false, "ui_icon": pui, "ui_icon_found": true}
	proof["sector_icon_no_require_unlock_none"] = state.source_sector_icon_state(null, null, free, large).get("icon") == null
	proof["sector_icon_content_beats_null_icon"] = state.source_sector_icon_state(content, null, null, large).get("branch") == "content"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorIconProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

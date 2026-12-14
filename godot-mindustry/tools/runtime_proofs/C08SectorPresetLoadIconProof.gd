extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var found: Dictionary = {"id": 1}
	var ui: Dictionary = {"id": 2}
	var full: Dictionary = {"id": 3}
	var r: Dictionary = state.source_sector_preset_load_icon_state(true, "groundZero", found, ui, full)
	proof["sector_preset_load_icon_key_built"] = r.get("ops") == [{"op": "atlas_find", "key": "sector-groundZero", "fallback": "terrain_region"}]
	proof["sector_preset_load_icon_both_same"] = is_same(r.get("ui_icon"), found) and is_same(r.get("full_icon"), found)
	proof["sector_preset_load_icon_ops_single"] = r.get("ops", []).size() == 1
	var kept: Dictionary = state.source_sector_preset_load_icon_state(false, "groundZero", found, ui, full)
	proof["sector_preset_load_icon_no_terrain_keeps_ui"] = is_same(kept.get("ui_icon"), ui)
	proof["sector_preset_load_icon_no_terrain_keeps_full"] = is_same(kept.get("full_icon"), full)
	proof["sector_preset_load_icon_no_terrain_no_ops"] = kept.get("ops", [1]).is_empty()
	proof["sector_preset_load_icon_name_verbatim"] = state.source_sector_preset_load_icon_state(true, "a b", found, ui, full).get("ops")[0].get("key") == "sector-a b"
	proof["sector_preset_load_icon_result_keys"] = r.has("ui_icon") and r.has("full_icon") and r.has("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorPresetLoadIconProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

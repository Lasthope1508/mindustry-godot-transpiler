extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_mods_load_icon_state("alpha", false, true, false, false)
	proof["mods_load_icon_icon_png"] = r.get("ops") == [["child", "icon.png"], ["new_texture", "icon.png"], ["set_filter", "linear"]] and r.get("icon_texture") == "icon.png" and r.get("error") == null
	var r2: Dictionary = state.source_mods_load_icon_state("alpha", false, false, true, false)
	proof["mods_load_icon_preview_fallback"] = r2.get("icon_texture") == "preview.png" and r2.get("ops", []).size() == 4
	var r3: Dictionary = state.source_mods_load_icon_state("alpha", false, false, false, false)
	proof["mods_load_icon_neither_exists"] = r3.get("ops") == [["child", "icon.png"], ["child", "preview.png"]] and r3.get("icon_texture") == null
	var r4: Dictionary = state.source_mods_load_icon_state("alpha", true, true, true, false)
	proof["mods_load_icon_headless_noop"] = r4.get("ops") == [] and r4.get("icon_texture") == null and r4.get("error") == null
	var r5: Dictionary = state.source_mods_load_icon_state("alpha", false, true, false, true)
	proof["mods_load_icon_throw_caught"] = r5.get("error") == "Failed to load icon for mod 'alpha'." and r5.get("icon_texture") == null and r5.get("ops", []).size() == 2
	proof["mods_load_icon_keys"] = r.keys() == ["ops", "icon_texture", "error"]
	proof["mods_load_icon_repeatable"] = state.source_mods_load_icon_state("alpha", false, true, false, false).get("ops") == r.get("ops")
	proof["mods_load_icon_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsLoadIconProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var packer: Dictionary = {"name": "packer"}
	var icon: Dictionary = {"name": "wet-ui"}
	var effect: Dictionary = {"outline": true, "ui_icon": icon}
	var r: Dictionary = state.source_status_effect_create_icons_state(effect, packer)
	proof["status_icons_super_first"] = r.get("ops").size() == 2 and r.get("ops")[0].get("op") == "super_create_icons"
	proof["status_icons_outline_op"] = r.get("ops")[1].get("op") == "make_outline"
	var effect2: Dictionary = {"outline": false, "ui_icon": icon}
	var r2: Dictionary = state.source_status_effect_create_icons_state(effect2, packer)
	proof["status_icons_no_outline"] = r2.get("ops").size() == 1 and r2.get("ops")[0].get("op") == "super_create_icons"
	proof["status_icons_page_ui"] = r.get("ops")[1].get("page") == "ui"
	proof["status_icons_make_new_true"] = r.get("ops")[1].get("make_new") == true
	proof["status_icons_gray_radius"] = r.get("ops")[1].get("outline_color") == "454545" and r.get("ops")[1].get("outline_radius") == 3
	proof["status_icons_packer_identity"] = is_same(r.get("ops")[0].get("packer"), packer) and is_same(r.get("ops")[1].get("packer"), packer)
	proof["status_icons_region_kept"] = is_same(r.get("ops")[1].get("region"), icon)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectCreateIconsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

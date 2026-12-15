extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var region: Dictionary = {"is_atlas_region": true, "found": true, "name": "copper"}
	var r: Dictionary = state.source_unlockable_content_make_outline_page_state("main", region, true, "454545", 3, false, true, "base", "res")
	proof["unlockable_content_make_outline_page_not_atlas"] = state.source_unlockable_content_make_outline_page_state("main", {"is_atlas_region": false, "found": true, "name": "copper"}, true, "454545", 3, false, true, "base", "res").get("ops") == []
	proof["unlockable_content_make_outline_page_not_found"] = state.source_unlockable_content_make_outline_page_state("main", {"is_atlas_region": true, "found": false, "name": "copper"}, true, "454545", 3, false, true, "base", "res").get("reg_name") == null
	var rh: Dictionary = state.source_unlockable_content_make_outline_page_state("main", region, true, "454545", 3, true, true, "base", "res")
	proof["unlockable_content_make_outline_page_has_outline_skip"] = rh.get("ops") == [] and rh.get("has_checked") == true and rh.get("outlined") == false
	proof["unlockable_content_make_outline_page_make_new_name"] = r.get("reg_name") == "copper-outline" and r.get("outlined") == true
	var rr: Dictionary = state.source_unlockable_content_make_outline_page_state("ui", region, false, "454545", 3, true, true, "base", "res")
	proof["unlockable_content_make_outline_page_reuse_name"] = rr.get("reg_name") == "copper" and rr.get("has_checked") == false and rr.get("ops")[4].get("page") == "ui"
	var rf: Dictionary = state.source_unlockable_content_make_outline_page_state("main", region, true, "454545", 3, false, false, "base", "res")
	proof["unlockable_content_make_outline_page_register_false"] = rf.get("ops").size() == 1 and rf.get("outlined") == false
	var names: Array = []
	for op in r.get("ops"):
		names.append(op.get("op"))
	proof["unlockable_content_make_outline_page_ops_order"] = names == ["register_outlined", "packer_get", "outline", "check_bleed", "packer_add", "dispose"]
	proof["unlockable_content_make_outline_page_result_shape"] = r.keys().size() == 4 and r.has("ops") and r.has("reg_name") and r.has("outlined") and r.has("has_checked")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentMakeOutlinePageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

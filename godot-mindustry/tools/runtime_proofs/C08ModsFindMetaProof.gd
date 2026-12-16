extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var files: Array = ["mod.json", "mod.hjson", "plugin.json", "plugin.hjson"]
	var r0: Dictionary = state.source_mods_find_meta_state(files, ["plugin.json", "mod.hjson"], "{name: x}", "{\"name\":\"x\"}", {"name": "x"}, null)
	proof["find_meta_first_existing_wins"] = r0.get("ops")[0] == ["child", "mod.json", false] and r0.get("ops")[1] == ["child", "mod.hjson", true] and r0.get("ops").size() == 7
	var r1: Dictionary = state.source_mods_find_meta_state(files, [], "", "", null, null)
	proof["find_meta_none_returns_null"] = r1.get("meta") == null and r1.get("error") == null and r1.get("ops").size() == 4
	var r2: Dictionary = state.source_mods_find_meta_state([], [], "", "", null, null)
	proof["find_meta_empty_list_npe"] = r2.get("error") == {"type": "NullPointerException"} and r2.get("ops") == []
	proof["find_meta_ops_order"] = r0.get("ops").slice(2) == [["read_string", "mod.hjson"], ["jval_read"], ["to_string_plain"], ["from_json", "ModMeta", "{\"name\":\"x\"}"], ["cleanup"]]
	var r3: Dictionary = state.source_mods_find_meta_state(files, ["mod.json"], "{bad", "", null, {"stage": "jval", "class_name": "ParseException", "message": "bad"})
	proof["find_meta_parse_throw"] = r3.get("error") == {"type": "ParseException", "message": "bad"} and r3.get("meta") == null and not (["cleanup"] in r3.get("ops"))
	var r4: Dictionary = state.source_mods_find_meta_state(files, ["mod.json"], "null", "null", null, null)
	proof["find_meta_null_meta_cleanup_npe"] = r4.get("error") == {"type": "NullPointerException"} and ["from_json", "ModMeta", "null"] in r4.get("ops")
	proof["find_meta_read_string_passed"] = ["read_string", "mod.hjson"] in r0.get("ops")
	proof["find_meta_returns_parsed"] = r0.get("meta") == {"name": "x"} and r0.get("error") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsFindMetaProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

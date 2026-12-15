extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_patch_asset_read_override_state("patches/a.json", {"token": "f"}, "{ \"x\" : 1 }", "{x:1}", "old", null)
	proof["override_sets_path"] = r0.get("path") == "patches/a.json"
	proof["override_sets_name"] = r0.get("name") == "a"
	proof["override_plain_patch"] = r0.get("patch") == "{x:1}"
	proof["override_ops_order"] = r0.get("ops") == [["read_string", {"token": "f"}], ["jval_read", "{ \"x\" : 1 }"], ["to_string", "plain"]]
	proof["override_ops_args"] = r0.get("ops")[1][1] == "{ \"x\" : 1 }" and r0.get("error") == null
	var r1: Dictionary = state.source_patch_asset_read_override_state("b.json", {"token": "f"}, "bad", "x", "old", {"error": "parse"})
	proof["override_error_keeps_old"] = r1.get("patch") == "old" and r1.get("error") == {"error": "parse"}
	proof["override_error_keeps_path"] = r1.get("path") == "b.json" and r1.get("name") == "b"
	proof["override_no_hash_ops"] = r0.get("ops").size() == 3
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PatchAssetReadOverrideProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_content_asset_read_override_state("dir/foo.json", {"token": "f"}, "unit", "{\"a\":1}", "old", null)
	proof["read_override_assigns_type"] = r0.get("type") == "unit"
	proof["read_override_sets_path"] = r0.get("path") == "dir/foo.json"
	proof["read_override_sets_name"] = r0.get("name") == "foo"
	proof["read_override_reads_data"] = r0.get("data") == "{\"a\":1}"
	proof["read_override_ops"] = r0.get("ops") == [["read_string", {"token": "f"}]] and r0.get("error") == null
	var r1: Dictionary = state.source_content_asset_read_override_state("dir\\bar.json", {"token": "f"}, "block", "x", "old", {"error": "io"})
	proof["read_override_error_keeps_old_data"] = r1.get("data") == "old" and r1.get("error") == {"error": "io"}
	proof["read_override_error_keeps_type_path"] = r1.get("type") == "block" and r1.get("path") == "dir/bar.json"
	proof["read_override_backslash_name"] = r1.get("name") == "dir\\bar"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentAssetReadOverrideProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var hash32: Array = []
	for i in 32:
		hash32.append(i)
	var r0: Dictionary = state.source_data_asset_read_override_state("music\\a.ogg", {"token": "f"}, hash32, {}, null)
	proof["override_sets_path"] = r0.get("path") == "music/a.ogg" and r0.get("name") == "music\\a"
	proof["override_sets_hash"] = r0.get("byte_hash") == hash32 and r0.get("string_hash") != null and r0.get("string_hash").length() == 52
	proof["override_sets_file"] = r0.get("override_cache_file") == {"token": "f"}
	proof["override_ops"] = r0.get("ops") == [["sha256", {"token": "f"}], ["add_override", r0.get("string_hash"), {"token": "f"}]] and r0.get("error") == null
	proof["override_registers_hash"] = r0.get("hash_to_file").get(r0.get("string_hash")) == {"token": "f"}
	var r1: Dictionary = state.source_data_asset_read_override_state("b.ogg", {"token": "f"}, hash32, {}, {"error": "io"})
	proof["override_error_keeps_path"] = r1.get("path") == "b.ogg" and r1.get("override_cache_file") == null and r1.get("error") == {"error": "io"} and r1.get("ops") == [["sha256", {"token": "f"}]]
	var r2: Dictionary = state.source_data_asset_read_override_state("c.ogg", {"token": "f"}, [1, 2], {}, null)
	proof["override_bad_hash_throws"] = r2.get("error") == "hash must be 32 bytes long: 2"
	proof["override_bad_hash_no_override"] = r2.get("override_cache_file") == null and r2.get("hash_to_file") == {}
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetReadOverrideProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_data_asset_read_from_zip_state("sounds\\a.ogg", {"token": "f"}, [1, 2, 3], false, "old.ogg", "old", {}, "cache", 0, null)
	proof["zip_sets_path"] = r0.get("path") == "sounds/a.ogg"
	proof["zip_sets_name"] = r0.get("name") == "sounds\\a"
	proof["zip_hashes_data"] = r0.get("byte_hash") != null and r0.get("byte_hash").size() == 32 and r0.get("string_hash") != null and r0.get("string_hash").length() == 52
	proof["zip_ops"] = r0.get("ops") == [["read_bytes", {"token": "f"}]] and r0.get("error") == null
	var r1: Dictionary = state.source_data_asset_read_from_zip_state("b.ogg", {"token": "f"}, [1], true, "old.ogg", "old", {}, "cache", 0, null)
	proof["zip_embedded_throws_before_set_path"] = r1.get("path") == "old.ogg" and r1.get("name") == "old" and r1.get("ops") == [] and r1.get("error") == {"error": "UnsupportedOperationException", "message": "Always-embedded assets need custom implementations for reading."}
	var r2: Dictionary = state.source_data_asset_read_from_zip_state("c.ogg", {"token": "f"}, [1], false, "old.ogg", "old", {}, "cache", 0, {"error": "io"})
	proof["zip_error_keeps_new_path"] = r2.get("path") == "c.ogg" and r2.get("name") == "c" and r2.get("error") == {"error": "io"}
	proof["zip_error_no_hash"] = r2.get("byte_hash") == null and r2.get("string_hash") == null and r2.get("wrote") == false
	var r3: Dictionary = state.source_data_asset_read_from_zip_state("d.ogg", {"token": "f"}, [1, 2, 3], false, "old.ogg", "old", {}, "cache", 3, null)
	proof["zip_wrote_flag"] = r0.get("wrote") == true and r3.get("wrote") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetReadFromZipProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var target: Dictionary = {"name": "old", "tiles": ["t1"], "width": 2, "height": 2, "labels": ["keep"], "tags": {"name": "old", "author": "me"}, "file": "old.msch"}
	var new_s: Dictionary = {"name": "new", "tiles": ["n1", "n2"], "width": 3, "height": 1, "labels": ["drop"], "tags": {"name": "new", "extra": "x"}, "file": "new.msch"}
	var loadouts: Dictionary = {"core-shard": ["old", "other", "old"]}
	var r0: Dictionary = state.source_schematics_overwrite_state(target, new_s, true, loadouts, false, "")
	proof["ovr_preview_disposed_removed"] = r0.get("preview_removed") == true and r0.get("ops").slice(0, 2) == [["dispose_preview", "old"], ["remove_preview", "old"]]
	var r1: Dictionary = state.source_schematics_overwrite_state(target, new_s, false, loadouts, false, "")
	proof["ovr_no_preview_skip"] = r1.get("preview_removed") == false and not r1.get("ops").has(["dispose_preview", "old"])
	proof["ovr_target_tiles_replaced"] = r0.get("target").get("tiles") == ["n1", "n2"] and r0.get("target").get("width") == 3 and r0.get("target").get("height") == 1
	proof["ovr_labels_from_target"] = r0.get("new_schematic").get("labels") == ["keep"]
	proof["ovr_tags_target_wins"] = r0.get("new_schematic").get("tags") == {"name": "old", "extra": "x", "author": "me"}
	proof["ovr_file_from_target"] = r0.get("new_schematic").get("file") == "old.msch" and r0.get("ops").has(["write", "old", "old.msch"])
	proof["ovr_loadouts_remove_first"] = r0.get("loadouts").get("core-shard") == ["other", "old"]
	var r2: Dictionary = state.source_schematics_overwrite_state(target, new_s, false, loadouts, true, "disk full")
	proof["ovr_write_error_logged"] = r2.get("ops").has(["log_err", "Failed to overwrite schematic 'old' (old.msch)"]) and r2.get("ops").has(["log_err", "disk full"]) and r2.get("ops").has(["show_exception", "disk full"])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsOverwriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

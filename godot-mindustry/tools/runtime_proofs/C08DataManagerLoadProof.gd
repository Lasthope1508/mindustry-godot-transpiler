extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var assets: Array = [
		{"name": "s1", "type": "sound"},
		{"name": "p1", "type": "patch"},
		{"name": "i1", "type": "image"},
		{"name": "s2", "type": "sound"},
		{"name": "c1", "type": "content"},
		{"name": "b1", "type": "bundle"},
		{"name": "m1", "type": "music"},
	]
	var r: Dictionary = state.source_data_manager_load_state(assets, false)
	var ops: Array = r.get("ops")
	proof["unload_first"] = ops[0] == ["unload"] and r.get("early_return") == false
	var empty: Dictionary = state.source_data_manager_load_state([], false)
	proof["empty_early_return"] = empty.get("early_return") == true and empty.get("ops") == [["unload"]] and empty.get("ordered_assets") == []
	proof["grouped_by_type"] = r.get("grouped").get("sound") == ["s1", "s2"] and r.get("grouped").get("patch") == ["p1"]
	proof["sound_load_args"] = ops.has(["sound_loader_load", ["s1", "s2"], ["m1"]])
	var headless: Dictionary = state.source_data_manager_load_state(assets, true)
	var hops: Array = headless.get("ops")
	proof["headless_skips_bundle_packer"] = not hops.has(["bundle_loader_load", ["b1"]]) and not hops.has(["packer_pack", ["i1"]]) and ops.has(["bundle_loader_load", ["b1"]]) and ops.has(["packer_pack", ["i1"]])
	proof["patcher_apply_args"] = ops.has(["patcher_apply", ["p1"], ["c1"]]) and hops.has(["patcher_apply", ["p1"], ["c1"]])
	proof["ordered_ordinal"] = r.get("ordered_assets") == ["p1", "c1", "b1", "i1", "s1", "s2", "m1"]
	proof["external_excludes_embedded"] = r.get("ordered_external_assets") == ["b1", "i1", "s1", "s2", "m1"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

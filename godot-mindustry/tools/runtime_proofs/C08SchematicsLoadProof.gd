extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var dir_files: Array = [
		{"file": "b.msch", "ext_equals": true, "schematic": {"name": "beta", "tags": {"name": "beta"}}},
		{"file": "note.txt", "ext_equals": false, "schematic": {"name": "nope", "tags": {"name": "nope"}}},
		{"file": "a.msch", "ext_equals": true, "schematic": {"name": "alpha", "tags": {"name": "alpha"}}},
	]
	var workshop: Array = [{"file": "w.msch", "schematic": {"name": "gamma", "tags": {"name": "gamma"}}}]
	var mod_files: Array = [
		{"mod": "mymod", "file": "m.msch", "schematic": {"name": "delta", "tags": {"name": "delta"}}},
		{"mod": "mymod", "file": "bad.msch", "schematic": null},
	]
	var r0: Dictionary = state.source_schematics_load_state(["basicShard", "basicFoundation"], dir_files, workshop, mod_files, false, false, 64, 2)
	proof["load_clears_and_loadouts_first"] = r0.get("ops").slice(0, 2) == [["clear"], ["load_loadouts"]]
	proof["load_directory_ext_filter"] = not r0.get("ops").has(["load_file", "note.txt"]) and r0.get("ops").has(["load_file", "b.msch"])
	proof["load_workshop_all_attempted"] = r0.get("ops").has(["load_file", "w.msch"])
	var delta: Dictionary = {}
	for s in r0.get("all"):
		if s.get("name") == "delta":
			delta = s
	proof["load_mod_assigns_mod"] = delta.get("mod") == "mymod" and r0.get("ops").has(["set_mod", "delta", "mymod"])
	proof["load_mod_null_no_assign"] = r0.get("all").size() == 4
	var names: Array = []
	for s in r0.get("all"):
		names.append(s.get("name"))
	proof["load_sorted_by_name"] = names == ["alpha", "beta", "delta", "gamma"]
	proof["load_shadow_buffer_posted"] = r0.get("ops").has(["post_shadow_buffer", 74])
	var r1: Dictionary = state.source_schematics_load_state([], [], [], [], false, true, 64, 2)
	proof["load_headless_no_post"] = not r1.get("ops").has(["post_shadow_buffer", 74]) and r1.get("all") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var schem: Dictionary = {"name": "base", "file_parent": "/workshop/123", "file_parent_name": "123", "tags": {}}
	var file: Dictionary = {"name": "base.msch", "extension": "msch", "read_throws": false, "error": null, "schematic": schem}
	var all_in: Array = [{"name": "old"}]
	var r: Dictionary = state.source_schematics_load_file_state(file, all_in, "msch", "/schem")
	var ops: Array = r.get("ops")
	var wrong: Dictionary = state.source_schematics_load_file_state({"name": "x.txt", "extension": "txt", "read_throws": false, "error": null, "schematic": schem}, all_in, "msch", "/schem")
	proof["wrong_extension_null"] = wrong.get("schematic") == null and wrong.get("ops").is_empty() and wrong.get("all").size() == 1
	proof["read_add_checkloadout_order"] = ops[0] == ["read", "base.msch"] and ops[1] == ["all_add", "base"] and ops[2] == ["check_loadout", "base", true]
	proof["steamid_tag_external"] = r.get("schematic").get("tags").get("steamid") == "123" and ops.has(["tags_put", "steamid", "123"])
	var local_schem: Dictionary = {"name": "loc", "file_parent": "/schem", "file_parent_name": "schem", "tags": {}}
	var local_r: Dictionary = state.source_schematics_load_file_state({"name": "loc.msch", "extension": "msch", "read_throws": false, "error": null, "schematic": local_schem}, [], "msch", "/schem")
	proof["no_steamid_in_directory"] = not local_r.get("schematic").get("tags").has("steamid")
	var err: Dictionary = {"message": "bad zip"}
	var thrown: Dictionary = state.source_schematics_load_file_state({"name": "bad.msch", "extension": "msch", "read_throws": true, "error": err, "schematic": null}, all_in, "msch", "/schem")
	proof["read_throw_logs_and_null"] = thrown.get("schematic") == null and thrown.get("ops").has(["log_err", "Failed to read schematic from file '@'", "bad.msch"]) and thrown.get("all").size() == 1
	proof["all_input_not_mutated"] = all_in.size() == 1 and r.get("all").size() == 2
	proof["tags_input_not_mutated"] = schem.get("tags").is_empty()
	proof["returned_schematic_identity_fields"] = r.get("schematic").get("name") == "base" and r.get("all")[1].get("name") == "base"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsLoadFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

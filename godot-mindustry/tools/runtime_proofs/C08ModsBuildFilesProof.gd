extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var special: Array = ["bundles", "sprites", "sprites-override", ".git"]
	var dir_mod: Dictionary = {"name": "d", "file_is_directory": true, "file_path": "/mods/d", "root_name": "d", "root_parent_present": true, "root_list": [{"name": "scripts", "is_directory": true, "walk": ["/mods/d/scripts/a.js", "/mods/d/scripts/b.js"]}, {"name": "sprites", "is_directory": true, "walk": ["/mods/d/sprites/x.png"]}, {"name": "mod.json", "is_directory": false, "walk": []}], "bundles_exists": true, "bundles_list": [{"name": "bundle.properties", "extension": "properties", "name_without_extension": "bundle", "path": "/mods/d/bundles/bundle.properties"}, {"name": "bundle_de.properties", "extension": "properties", "name_without_extension": "bundle_de", "path": "/mods/d/bundles/bundle_de.properties"}, {"name": "other.properties", "extension": "properties", "name_without_extension": "other", "path": "/mods/d/bundles/other.properties"}]}
	var r0: Dictionary = state.source_mods_build_files_state([dir_mod], special, [{"locale": ""}, {"locale": "de"}], {})
	proof["build_tree_paths_directory_mod"] = ["tree_add_file", "scripts/a.js", "/mods/d/scripts/a.js"] in r0.get("ops") and ["tree_add_file", "scripts/b.js", "/mods/d/scripts/b.js"] in r0.get("ops")
	var zip_mod: Dictionary = {"name": "z", "file_is_directory": false, "file_path": "/mods/z.zip", "root_name": "zroot", "root_parent_present": true, "root_list": [{"name": "data", "is_directory": true, "walk": ["zroot/data/x.json"]}], "bundles_exists": false, "bundles_list": []}
	var r1: Dictionary = state.source_mods_build_files_state([zip_mod], special, [], {})
	proof["build_tree_paths_zip_folder"] = ["tree_add_file", "data/x.json", "zroot/data/x.json"] in r1.get("ops")
	proof["build_special_folders_skipped"] = not (["tree_add_file", "sprites/x.png", "/mods/d/sprites/x.png"] in r0.get("ops"))
	proof["build_bundles_collected"] = r0.get("bundles").get("bundle") == ["/mods/d/bundles/bundle.properties"] and r0.get("bundles").get("bundle_de") == ["/mods/d/bundles/bundle_de.properties"] and not r0.get("bundles").has("other")
	proof["build_bundle_locale_chain"] = ["properties_load", "bundle", "/mods/d/bundles/bundle.properties"] in r0.get("ops") and ["properties_load", "bundle_de", "/mods/d/bundles/bundle_de.properties"] in r0.get("ops")
	var r2: Dictionary = state.source_mods_build_files_state([dir_mod], special, [{"locale": ""}], {"/mods/d/bundles/bundle.properties": {"throws": true, "error": "parse"}})
	proof["build_bundle_load_error_logged"] = ["log_err", "Error loading bundle: /mods/d/bundles/bundle.properties/bundle", "parse"] in r2.get("ops") and r2.get("error") == null
	proof["build_event_before_bundle_load"] = r0.get("ops").find(["fire", "FileTreeInitEvent"]) < r0.get("ops").find(["properties_load", "bundle", "/mods/d/bundles/bundle.properties"])
	var bad_mod: Dictionary = {"name": "b", "file_is_directory": true, "file_path": "/mods/verylongname", "root_name": "b", "root_parent_present": true, "root_list": [{"name": "s", "is_directory": true, "walk": ["/x"]}], "bundles_exists": false, "bundles_list": []}
	var r3: Dictionary = state.source_mods_build_files_state([bad_mod], special, [], {})
	proof["build_substring_bounds_error"] = r3.get("error") != null and r3.get("error").get("type") == "StringIndexOutOfBoundsException"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsBuildFilesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var validator: Dictionary = {"token": "v"}
	var recursive: Dictionary = {"token": "rec"}
	var r0: Dictionary = state.source_scripts_load_source_mod_state("mymod", "foo", "root/scripts", "file:/root/scripts/", validator, null, false, recursive, true, false)
	proof["load_mod_plain_module_source"] = r0.get("result").get("uri") == "mymod/foo.js" and r0.get("result").get("reader_buffer_size") == 8192 and r0.get("result").get("root_uri") == "file:/root/scripts/" and is_same(r0.get("result").get("validator"), validator) and r0.get("matched") == false and r0.get("locate_checked") == false
	var r1: Dictionary = state.source_scripts_load_source_mod_state("mymod", "foo", "root/scripts", "file:/root/scripts/", validator, null, false, recursive, false, true)
	proof["load_mod_missing_returns_null"] = r1.get("result") == null
	proof["load_mod_directory_short_circuit"] = r1.get("is_directory_checked") == false and r0.get("is_directory_checked") == true
	var required: Dictionary = {"name": "othermod", "root_scripts": "mods/other/scripts"}
	var r2: Dictionary = state.source_scripts_load_source_mod_state("mymod", "othermod/lib/util", "root/scripts", "file:/root/scripts/", validator, required, false, recursive, true, false)
	proof["load_mod_required_mod_recursion"] = r2.get("current_mod_changed") == true and r2.get("current_mod_after") == "othermod" and r2.get("ops").has(["load_source_recursive", "mymod", "lib/util", "mods/other/scripts", validator]) and is_same(r2.get("result"), recursive)
	var r3: Dictionary = state.source_scripts_load_source_mod_state("mymod", "sub/util", "root/scripts", "file:/root/scripts/", validator, null, true, recursive, true, false)
	proof["load_mod_folder_fallback_recursion"] = r3.get("current_mod_changed") == false and r3.get("ops").has(["load_source_recursive", "mymod", "util", "root/scripts/sub", validator])
	var r4: Dictionary = state.source_scripts_load_source_mod_state("mymod", "sub/util", "root/scripts", "file:/root/scripts/", validator, null, false, recursive, true, false)
	proof["load_mod_folder_missing_null"] = r4.get("result") == null and r4.get("locate_checked") == true
	proof["load_mod_regex_lazy_group"] = r2.get("group1") == "othermod" and r2.get("group2") == "lib/util" and r2.get("matched") == true
	proof["load_mod_source_mod_kept_in_uri"] = r2.get("ops")[2][1] == "mymod" and r0.get("result").get("uri").begins_with("mymod/")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsLoadSourceModProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

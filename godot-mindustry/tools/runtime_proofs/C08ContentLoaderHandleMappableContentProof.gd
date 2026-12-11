extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.handleMappableContent(MappableContent) (N2703): core/src/mindustry/core/ContentLoader.java
	var copper: Dictionary = {"name": "copper", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var s1: Dictionary = {"content_map": [[copper]], "content_name_map": [{}], "name_map": {}, "last_added": copper, "current_mod": null}
	var r1: Dictionary = state.source_content_loader_handle_mappable_content_state(copper, s1)
	proof["handle_mappable_put_both_maps"] = r1.get("error") == null and is_same(s1["content_name_map"][0]["copper"], copper) and is_same(s1["name_map"]["copper"], copper)
	proof["handle_mappable_null_mod_minfo_untouched"] = copper["minfo"]["mod"] == null and copper["minfo"]["source_file"] == null
	var copper2: Dictionary = {"name": "copper", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	s1["content_map"][0].append(copper2)
	var r2: Dictionary = state.source_content_loader_handle_mappable_content_state(copper2, s1)
	proof["handle_mappable_duplicate_throws_message"] = r2.get("error") == "Two content objects defined with the same name: 'copper'"
	proof["handle_mappable_duplicate_peek_popped"] = s1["content_map"][0].size() == 1 and is_same(s1["content_map"][0][0], copper)
	var copper3: Dictionary = {"name": "copper", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var lead: Dictionary = {"name": "lead", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var s2: Dictionary = {"content_map": [[copper3, lead]], "content_name_map": [{"copper": copper}], "name_map": {"copper": copper}, "last_added": lead, "current_mod": null}
	var r3: Dictionary = state.source_content_loader_handle_mappable_content_state(copper3, s2)
	proof["handle_mappable_duplicate_non_peek_kept"] = r3.get("error") != null and s2["content_map"][0].size() == 2
	var modded: Dictionary = {"name": "moditem", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var s3: Dictionary = {"content_map": [[modded]], "content_name_map": [{}], "name_map": {}, "last_added": modded, "current_mod": "mymod"}
	state.source_content_loader_handle_mappable_content_state(modded, s3)
	proof["handle_mappable_mod_assigned"] = modded["minfo"]["mod"] == "mymod"
	proof["handle_mappable_source_file_defaulted"] = modded["minfo"]["source_file"] == "moditem"
	var modded2: Dictionary = {"name": "moditem2", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": "custom.json"}}
	var s4: Dictionary = {"content_map": [[modded2]], "content_name_map": [{}], "name_map": {}, "last_added": modded2, "current_mod": "mymod"}
	state.source_content_loader_handle_mappable_content_state(modded2, s4)
	proof["handle_mappable_source_file_kept"] = modded2["minfo"]["source_file"] == "custom.json"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderHandleMappableContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

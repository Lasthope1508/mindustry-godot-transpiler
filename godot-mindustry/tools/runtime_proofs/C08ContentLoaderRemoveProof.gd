extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.remove(Content) (N2703): core/src/mindustry/core/ContentLoader.java
	var copper: Dictionary = {"name": "copper", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var lead: Dictionary = {"name": "lead", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var tin: Dictionary = {"name": "tin", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var s1: Dictionary = {"content_map": [[copper, lead, tin]], "content_name_map": [{"copper": copper, "lead": lead, "tin": tin}], "name_map": {"copper": copper, "lead": lead, "tin": tin}, "last_added": tin, "current_mod": null}
	var r0: Dictionary = state.source_content_loader_remove_state(null, s1)
	proof["remove_null_noop_no_call"] = r0.get("remove_content_called") == false and s1["content_map"][0].size() == 3
	var r1: Dictionary = state.source_content_loader_remove_state(lead, s1)
	proof["remove_removed_from_seq"] = s1["content_map"][0].size() == 2
	proof["remove_order_preserved_shift"] = is_same(s1["content_map"][0][0], copper) and is_same(s1["content_map"][0][1], tin)
	proof["remove_name_entries_removed"] = not s1["content_name_map"][0].has("lead") and not s1["name_map"].has("lead")
	proof["remove_remove_content_called"] = r1.get("remove_content_called") == true
	var copper2: Dictionary = {"name": "copper", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var s2: Dictionary = {"content_map": [[copper]], "content_name_map": [{"copper": copper}], "name_map": {"copper": copper2}, "last_added": copper, "current_mod": null}
	state.source_content_loader_remove_state(copper, s2)
	proof["remove_global_name_kept_if_other"] = is_same(s2["name_map"]["copper"], copper2) and not s2["content_name_map"][0].has("copper")
	var plain: Dictionary = {"name": null, "type_ordinal": 1, "is_mappable": false, "minfo": null}
	var s3: Dictionary = {"content_map": [[], [plain]], "content_name_map": [{}, {"x": copper}], "name_map": {"x": copper}, "last_added": plain, "current_mod": null}
	var r3: Dictionary = state.source_content_loader_remove_state(plain, s3)
	proof["remove_non_mappable_seq_only"] = s3["content_map"][1].is_empty() and s3["content_name_map"][1].has("x") and s3["name_map"].has("x") and r3.get("remove_content_called") == true
	var ghost: Dictionary = {"name": "ghost", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var s4: Dictionary = {"content_map": [[copper]], "content_name_map": [{"copper": copper}], "name_map": {"copper": copper}, "last_added": copper, "current_mod": null}
	var r4: Dictionary = state.source_content_loader_remove_state(ghost, s4)
	proof["remove_absent_still_calls"] = r4.get("remove_content_called") == true and s4["content_map"][0].size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderRemoveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.removeLast() (N2703): core/src/mindustry/core/ContentLoader.java
	var copper: Dictionary = {"name": "copper", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var lead: Dictionary = {"name": "lead", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var s1: Dictionary = {"content_map": [[copper, lead], []], "content_name_map": [{"copper": copper, "lead": lead}, {}], "name_map": {"copper": copper, "lead": lead}, "last_added": lead, "current_mod": null}
	var r1: Dictionary = state.source_content_loader_remove_last_state(s1)
	proof["remove_last_peek_match_popped"] = r1.get("removed") == true and s1["content_map"][0].size() == 1 and is_same(s1["content_map"][0][0], copper)
	proof["remove_last_mappable_name_entry_removed"] = not s1["content_name_map"][0].has("lead") and s1["content_name_map"][0].has("copper")
	proof["remove_last_global_name_map_kept"] = s1["name_map"].has("lead")
	proof["remove_last_last_added_not_cleared"] = is_same(s1["last_added"], lead)
	proof["remove_last_other_type_seq_untouched"] = s1["content_map"][1].is_empty()
	var s2: Dictionary = {"content_map": [[copper]], "content_name_map": [{"copper": copper}], "name_map": {}, "last_added": null, "current_mod": null}
	var r2: Dictionary = state.source_content_loader_remove_last_state(s2)
	proof["remove_last_null_last_added_noop"] = r2.get("removed") == false and s2["content_map"][0].size() == 1 and r2.get("error") == null
	var s3: Dictionary = {"content_map": [[copper, lead]], "content_name_map": [{"copper": copper, "lead": lead}], "name_map": {}, "last_added": copper, "current_mod": null}
	var r3: Dictionary = state.source_content_loader_remove_last_state(s3)
	proof["remove_last_peek_mismatch_noop"] = r3.get("removed") == false and s3["content_map"][0].size() == 2 and s3["content_name_map"][0].has("copper")
	var s4: Dictionary = {"content_map": [[]], "content_name_map": [{}], "name_map": {}, "last_added": copper, "current_mod": null}
	var r4: Dictionary = state.source_content_loader_remove_last_state(s4)
	proof["remove_last_empty_seq_error"] = r4.get("removed") == false and r4.get("error") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderRemoveLastProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

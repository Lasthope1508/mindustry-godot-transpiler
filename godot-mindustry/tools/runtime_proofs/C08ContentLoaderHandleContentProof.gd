extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.handleContent(Content) (N2703): core/src/mindustry/core/ContentLoader.java
	var copper: Dictionary = {"name": "copper", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var lead: Dictionary = {"name": "lead", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var s1: Dictionary = {"content_map": [[], []], "content_name_map": [{}, {}], "name_map": {}, "last_added": null, "current_mod": null}
	var r1: Dictionary = state.source_content_loader_handle_content_state(copper, s1)
	proof["handle_content_last_added_set"] = is_same(s1["last_added"], copper) and is_same(r1.get("last_added"), copper)
	proof["handle_content_appended_to_type_seq"] = s1["content_map"][0].size() == 1
	proof["handle_content_identity_preserved"] = is_same(s1["content_map"][0][0], copper)
	proof["handle_content_returns_same_state"] = is_same(r1.get("state"), s1)
	proof["handle_content_other_seq_untouched"] = s1["content_map"][1].is_empty()
	proof["handle_content_name_maps_untouched"] = s1["content_name_map"][0].is_empty() and s1["name_map"].is_empty()
	state.source_content_loader_handle_content_state(lead, s1)
	proof["handle_content_append_order"] = is_same(s1["content_map"][0][0], copper) and is_same(s1["content_map"][0][1], lead)
	proof["handle_content_last_added_overwritten"] = is_same(s1["last_added"], lead)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderHandleContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

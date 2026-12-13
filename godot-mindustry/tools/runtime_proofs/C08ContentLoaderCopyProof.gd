extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.copy() (N2747, core/src/mindustry/core/ContentLoader.java)
	var copper: Dictionary = {"name": "copper"}
	var init_cb: Dictionary = {"cb": 1}
	var mapper: Array = [[copper]]
	var original: Dictionary = {"initialization": [init_cb], "last_added": copper, "current_mod": {"name": "mod"}, "temporary_mapper": mapper, "name_map": {"copper": copper}, "content_map": [[copper], []], "content_name_map": [{"copper": copper}, {}]}
	var copied: Dictionary = state.source_content_loader_copy_state(original).get("copy")
	proof["copy_fresh_collections"] = not is_same(copied.get("content_map"), original.get("content_map")) and not is_same(copied.get("content_map")[0], original.get("content_map")[0]) and not is_same(copied.get("name_map"), original.get("name_map")) and not is_same(copied.get("initialization"), original.get("initialization"))
	proof["copy_elements_shared"] = is_same(copied.get("content_map")[0][0], copper) and is_same(copied.get("initialization")[0], init_cb)
	proof["copy_refs_shared"] = is_same(copied.get("last_added"), copper) and is_same(copied.get("temporary_mapper"), mapper) and is_same(copied.get("current_mod"), original.get("current_mod"))
	proof["copy_name_map_copied"] = is_same(copied.get("name_map").get("copper"), copper)
	proof["copy_per_type_copied"] = copied.get("content_map").size() == 2 and is_same(copied.get("content_name_map")[0].get("copper"), copper)
	copied.get("content_map")[0].append({"name": "lead"})
	proof["copy_original_untouched"] = original.get("content_map")[0].size() == 1
	var empty: Dictionary = state.source_content_loader_copy_state({"initialization": [], "last_added": null, "current_mod": null, "temporary_mapper": null, "name_map": {}, "content_map": [], "content_name_map": []}).get("copy")
	proof["copy_empty_types"] = empty.get("content_map").is_empty() and empty.get("last_added") == null
	proof["copy_result_keys"] = copied.keys() == ["initialization", "last_added", "current_mod", "temporary_mapper", "name_map", "content_map", "content_name_map"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

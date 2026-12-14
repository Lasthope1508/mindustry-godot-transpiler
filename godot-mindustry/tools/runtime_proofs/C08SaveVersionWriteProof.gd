extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tags := {"token": "tags"}
	var r: Dictionary = state.source_save_version_write_state(tags, true, "", "")
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[1])
	proof["meta_extra_tags"] = r.get("ops")[0] == ["write_region", "meta", tags]
	proof["patches_embed_assets"] = r.get("ops")[1] == ["write_region", "patches", true] and state.source_save_version_write_state(tags, false, "", "").get("ops")[1] == ["write_region", "patches", false]
	proof["region_order"] = names == ["meta", "patches", "content", "map", "entities", "markers", "custom"]
	proof["custom_net_false"] = r.get("ops").back() == ["write_region", "custom", false]
	var t: Dictionary = state.source_save_version_write_state(tags, true, "entities", "io-ent")
	proof["throw_stops"] = t.get("completed") == false and t.get("ops").size() == 5 and t.get("ops").back() == ["write_region", "entities"]
	proof["identity_extra_tags"] = is_same(r.get("ops")[0][2], tags)
	proof["completed_no_throw"] = r.get("completed") == true and r.get("error") == ""
	proof["error_passthrough"] = t.get("error") == "io-ent"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

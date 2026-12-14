extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ctx := {"token": "ctx"}
	var r: Dictionary = state.source_save_version_read_state(13, ctx, "", "")
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[1] if op[0] == "read_region" else op[0])
	proof["meta_first_context"] = r.get("ops")[0] == ["read_region", "meta", ctx] and is_same(r.get("ops")[0][2], ctx)
	proof["patches_v12_only"] = names.has("patches") and not state.source_save_version_read_state(11, ctx, "", "").get("ops").any(func(op): return op.size() > 1 and op[1] == "patches")
	proof["markers_v8_only"] = names.has("markers") and not state.source_save_version_read_state(7, ctx, "", "").get("ops").any(func(op): return op.size() > 1 and op[1] == "markers")
	proof["region_order"] = names == ["meta", "patches", "content", "map", "entities", "markers", "custom", "set_temporary_mapper"]
	proof["mapper_cleared_success"] = r.get("mapper_cleared") == true and r.get("completed") == true and r.get("error") == "" and r.get("ops").back() == ["set_temporary_mapper", null]
	var t1: Dictionary = state.source_save_version_read_state(13, ctx, "map", "io-map")
	proof["throw_in_try_clears"] = t1.get("mapper_cleared") == true and t1.get("completed") == false and t1.get("error") == "io-map" and t1.get("ops").back() == ["set_temporary_mapper", null] and t1.get("ops").size() == 5
	var t2: Dictionary = state.source_save_version_read_state(13, ctx, "meta", "io-meta")
	var t3: Dictionary = state.source_save_version_read_state(13, ctx, "patches", "io-patches")
	proof["throw_before_try_no_clear"] = t2.get("mapper_cleared") == false and t2.get("ops").size() == 1 and t3.get("mapper_cleared") == false and t3.get("ops").size() == 2 and t3.get("error") == "io-patches"
	proof["absent_region_no_throw"] = state.source_save_version_read_state(11, ctx, "patches", "x").get("completed") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

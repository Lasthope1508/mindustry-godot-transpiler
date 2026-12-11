extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.setTemporaryMapper(MappableContent[][]) (N2699): core/src/mindustry/core/ContentLoader.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var mapper: Array = [["a"], ["b", "c"]]
	var st: Dictionary = {"temporary_mapper": null, "current_mod": "m"}
	var r: Dictionary = state.source_content_loader_set_temporary_mapper_state(mapper, st)
	proof["mapper_stored"] = st.get("temporary_mapper") == mapper
	proof["mapper_identity"] = is_same(r.get("temporary_mapper"), mapper)
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["other_field_kept"] = st.get("current_mod") == "m"
	proof["null_clears"] = state.source_content_loader_set_temporary_mapper_state(null, st).get("temporary_mapper") == null and st.get("temporary_mapper") == null
	proof["two_keys"] = r.size() == 2
	proof["overwrite"] = state.source_content_loader_set_temporary_mapper_state([], st).get("temporary_mapper") == []
	proof["inner_kept"] = mapper[1] == ["b", "c"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderSetTemporaryMapperProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

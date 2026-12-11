extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.setCurrentMod(LoadedMod) (N2699): core/src/mindustry/core/ContentLoader.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var mod_token: Dictionary = {"name": "mod-a"}
	var st: Dictionary = {"current_mod": null, "last_added": "x"}
	var r: Dictionary = state.source_content_loader_set_current_mod_state(mod_token, st)
	proof["mod_stored"] = st.get("current_mod") == mod_token
	proof["mod_identity"] = is_same(r.get("current_mod"), mod_token)
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["other_field_kept"] = st.get("last_added") == "x"
	proof["null_clears"] = state.source_content_loader_set_current_mod_state(null, st).get("current_mod") == null and st.get("current_mod") == null
	proof["two_keys"] = r.size() == 2
	proof["overwrite"] = state.source_content_loader_set_current_mod_state("mod-b", st).get("current_mod") == "mod-b"
	proof["state_size_kept"] = st.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderSetCurrentModProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

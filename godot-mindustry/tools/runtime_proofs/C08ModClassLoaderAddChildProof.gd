extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ModClassLoader.addChild(ClassLoader) (N2684): core/src/mindustry/mod/ModClassLoader.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Array = ["loader_a"]
	var result: Dictionary = state.source_mod_class_loader_add_child_state(base, "loader_b")
	proof["add_child_appended"] = result.get("children", []) == ["loader_a", "loader_b"]
	proof["add_child_order_kept"] = result.get("children", [])[0] == "loader_a"
	proof["add_child_input_unmutated"] = base.size() == 1
	proof["add_child_duplicate_kept"] = state.source_mod_class_loader_add_child_state(base, "loader_a").get("children", []).size() == 2
	var with_null: Dictionary = state.source_mod_class_loader_add_child_state(base, null)
	proof["add_child_null_appended"] = with_null.get("children", []).size() == 2 and with_null.get("children", [])[1] == null
	proof["add_child_empty_list"] = state.source_mod_class_loader_add_child_state([], "loader_c").get("children", []) == ["loader_c"]
	proof["add_child_size_grows"] = result.get("children", []).size() == 2
	proof["add_child_one_key_envelope"] = result.size() == 1 and result.has("children")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModClassLoaderAddChildProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

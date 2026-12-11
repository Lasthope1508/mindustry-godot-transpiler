extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataManager.clearGeneratedImages() (N2684): core/src/mindustry/mod/DataManager.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var images: Array = [
		{"name": "gen_a", "path": "generated/a.png"},
		{"name": "normal_a", "path": "sprites/a.png"},
		{"name": "nested", "path": "sprites/generated/b.png"},
		{"name": "gen_b", "path": "generated/"},
		{"name": "normal_b", "path": "ui/b.png"},
	]
	var result: Dictionary = state.source_data_manager_clear_generated_images_state(images)
	proof["clear_generated_images_removed"] = not result.get("images", []).has("gen_a")
	proof["clear_generated_images_normal_kept"] = result.get("images", []).has("normal_a")
	proof["clear_generated_images_prefix_only"] = result.get("images", []).has("nested")
	proof["clear_generated_images_exact_prefix_removed"] = not result.get("images", []).has("gen_b")
	proof["clear_generated_images_order_kept"] = result.get("images", []) == ["normal_a", "nested", "normal_b"]
	proof["clear_generated_images_input_unmutated"] = images.size() == 5
	proof["clear_generated_images_empty_input"] = state.source_data_manager_clear_generated_images_state([]).get("images", []).is_empty()
	proof["clear_generated_images_one_key_envelope"] = result.size() == 1 and result.has("images")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerClearGeneratedImagesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

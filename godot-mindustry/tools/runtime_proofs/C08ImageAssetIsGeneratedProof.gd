extends Node

const asset_state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- ImageAsset.isGenerated() (N2631):
# ImageAsset.isGenerated() (core/src/mindustry/mod/data/ImageAsset.java):
#     public boolean isGenerated(){
#         return path.startsWith("generated/");
# String prefix check; GD `begins_with` is the same check as Java startsWith.

	proof["image_asset_is_generated_true"] = asset_state.source_image_asset_is_generated_state("generated/foo.png").get("is_generated") == true
	proof["image_asset_is_generated_sprites_false"] = asset_state.source_image_asset_is_generated_state("sprites/foo.png").get("is_generated") == false
	proof["image_asset_is_generated_empty_false"] = asset_state.source_image_asset_is_generated_state("").get("is_generated") == false
	proof["image_asset_is_generated_no_slash_false"] = asset_state.source_image_asset_is_generated_state("generated").get("is_generated") == false
	proof["image_asset_is_generated_case_sensitive"] = asset_state.source_image_asset_is_generated_state("Generated/x.png").get("is_generated") == false
	var result: Dictionary = asset_state.source_image_asset_is_generated_state("generated/foo.png")
	proof["image_asset_is_generated_returns_bool"] = typeof(result.get("is_generated")) == TYPE_BOOL
	proof["image_asset_is_generated_result_has_key"] = result.has("is_generated")
	proof["image_asset_is_generated_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ImageAssetIsGeneratedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

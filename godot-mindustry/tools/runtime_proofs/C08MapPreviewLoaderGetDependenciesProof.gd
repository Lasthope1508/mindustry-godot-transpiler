extends Node

const maps_state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapPreviewLoader.getDependencies(String, Fi, TextureParameter) (N2629):
	# MapPreviewLoader.getDependencies(String, Fi, TextureParameter) (MapPreviewLoader.java:51-52):
	#     public Seq<AssetDescriptor> getDependencies(String fileName, Fi file, TextureParameter parameter){
	#         return Seq.with(new AssetDescriptor<>("contentcreate", Content.class));
	# The proof drives the pure function with
	# synthetic frames (no live tick, no game
	# state). The dependency list is constant.

	# Exactly one dependency.
	var result: Dictionary = maps_state.source_map_preview_loader_get_dependencies_state()
	proof["dependencies_has_one"] = (result.get("dependencies") as Array).size() == 1

	# The single dependency is the contentcreate Content asset.
	proof["dependencies_first_is_contentcreate"] = (result.get("dependencies") as Array)[0] == "contentcreate:Content"

	# The full value matches exactly.
	proof["dependencies_exact_value"] = result.get("dependencies") == ["contentcreate:Content"]

	# The value is an Array, not a String.
	proof["dependencies_is_array"] = typeof(result.get("dependencies")) == TYPE_ARRAY

	# The descriptor is not a bare name.
	proof["dependencies_returns_array_not_string"] = typeof(result.get("dependencies")) != TYPE_STRING

	# The result carries the dependencies key.
	proof["dependencies_result_has_key"] = result.has("dependencies")

	# The result carries exactly the one envelope key.
	proof["dependencies_result_single_key"] = result.size() == 1 and result.has("dependencies")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = maps_state.source_map_preview_loader_get_dependencies_state()
	proof["dependencies_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPreviewLoaderGetDependenciesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

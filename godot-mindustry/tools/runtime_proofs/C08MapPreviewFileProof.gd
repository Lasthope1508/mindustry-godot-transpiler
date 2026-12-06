extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.previewFile() (N2595):
	# Map.previewFile() (Map.java:74-76):
	#     public Fi previewFile(){
	#         return Vars.mapPreviewDirectory.child((workshop ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");
	#     }
	# Vars.mapPreviewDirectory is the precomputed
	# global preview directory (Vars.java:232) --
	# the frame carries its path String, never the
	# live Vars. Fi.child() joins with "/" on
	# Linux (arc Fi.java:732). The ternary picks
	# file.parent().name() for workshop maps and
	# file.nameWithoutExtension() otherwise --
	# both are precomputed String inputs, pinned
	# separately. This slice ports ONLY
	# previewFile: it does not touch cacheFile() /
	# toString() (the other two N2595 methods)
	# and does not touch createSteamPreview()
	# (Map.java:214-217, a different live Steam
	# method with an exists()/extEquals guard).

	var directory: String = "maps/previews"
	var parent_name: String = "workshop-maps"
	var name_no_ext: String = "my-map"

	# The workshop branch uses the parent name.
	var workshop_result: Dictionary = map_state.source_map_preview_file_state(directory, true, parent_name, name_no_ext)
	proof["preview_file_workshop_uses_parent_name"] = workshop_result.get("preview_file") == "maps/previews/workshop-maps_v2.png"

	# The non-workshop branch uses the name
	# without extension.
	var plain_result: Dictionary = map_state.source_map_preview_file_state(directory, false, parent_name, name_no_ext)
	proof["preview_file_non_workshop_uses_name_without_extension"] = plain_result.get("preview_file") == "maps/previews/my-map_v2.png"

	# The result carries exactly the one envelope key.
	proof["preview_file_returns_one_key_envelope"] = workshop_result.size() == 1 and workshop_result.has("preview_file")

	# The value is a real String, not a Dictionary.
	proof["preview_file_returns_string"] = typeof(workshop_result.get("preview_file")) == TYPE_STRING

	# Both branches end with the preview suffix.
	proof["preview_file_ends_with_v2_png"] = str(workshop_result.get("preview_file")).ends_with("_v2.png") and str(plain_result.get("preview_file")).ends_with("_v2.png")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_preview_file_state(directory, true, parent_name, name_no_ext)
	proof["preview_file_deterministic"] = again == workshop_result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = map_state.source_map_preview_file_state(directory, true, parent_name, name_no_ext)
	proof["preview_file_stateless_across_calls"] = third == workshop_result

	# The result carries the preview_file key.
	proof["preview_file_result_has_preview_file_key"] = workshop_result.has("preview_file")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPreviewFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

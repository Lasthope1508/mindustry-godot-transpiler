extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.cacheFile() (N2595):
	# Map.cacheFile() (Map.java:78-80):
	#     public Fi cacheFile(){
	#         return Vars.mapPreviewDirectory.child(workshop ? file.parent().name() + "-workshop-cache.dat" : file.nameWithoutExtension() + "-cache_v2.dat");
	#     }
	# Same frame as previewFile(): the precomputed
	# preview-directory path (Vars.java:232), the
	# workshop flag, and the two precomputed name
	# inputs. The workshop branch appends
	# "-workshop-cache.dat" to the parent name,
	# the non-workshop branch appends
	# "-cache_v2.dat" to the name without
	# extension -- the SUFFIXES differ per branch,
	# so the proof pins both branches separately.
	# This slice ports ONLY cacheFile: it does not
	# touch previewFile() / toString() (the other
	# two N2595 methods).

	var directory: String = "maps/previews"
	var parent_name: String = "workshop-maps"
	var name_no_ext: String = "my-map"

	# The workshop branch is the parent name plus
	# "-workshop-cache.dat".
	var workshop_result: Dictionary = map_state.source_map_cache_file_state(directory, true, parent_name, name_no_ext)
	proof["cache_file_workshop_uses_workshop_cache_dat"] = workshop_result.get("cache_file") == "maps/previews/workshop-maps-workshop-cache.dat"

	# The non-workshop branch is the name without
	# extension plus "-cache_v2.dat".
	var plain_result: Dictionary = map_state.source_map_cache_file_state(directory, false, parent_name, name_no_ext)
	proof["cache_file_non_workshop_uses_cache_v2_dat"] = plain_result.get("cache_file") == "maps/previews/my-map-cache_v2.dat"

	# The result carries exactly the one envelope key.
	proof["cache_file_returns_one_key_envelope"] = workshop_result.size() == 1 and workshop_result.has("cache_file")

	# The value is a real String, not a Dictionary.
	proof["cache_file_returns_string"] = typeof(workshop_result.get("cache_file")) == TYPE_STRING

	# Both branches end with the .dat suffix.
	proof["cache_file_ends_with_dat"] = str(workshop_result.get("cache_file")).ends_with(".dat") and str(plain_result.get("cache_file")).ends_with(".dat")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_cache_file_state(directory, true, parent_name, name_no_ext)
	proof["cache_file_deterministic"] = again == workshop_result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = map_state.source_map_cache_file_state(directory, true, parent_name, name_no_ext)
	proof["cache_file_stateless_across_calls"] = third == workshop_result

	# The result carries the cache_file key.
	proof["cache_file_result_has_cache_file_key"] = workshop_result.has("cache_file")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapCacheFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

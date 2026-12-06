extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.toString() (N2595):
	# Map.toString() (Map.java:247-253):
	#     public String toString(){
	#         return "Map{" +
	#         "file='" + file + '\'' +
	#         ", custom=" + custom +
	#         ", tags=" + tags +
	#         '}';
	#     }
	# `file` is a Fi -- the frame carries its path
	# String. `custom` is a bool, rendered
	# "true"/"false" lowercase by Java
	# String.valueOf(boolean). `tags` is a
	# StringMap -- the frame carries the
	# PRECOMPUTED tags_string in arc
	# ObjectMap.toString() format ({k=v, k=v},
	# hash-table internal order, verified at
	# arc-core ObjectMap.java:638-640); GD does
	# NOT reproduce hash order, so the tags are
	# never joined from a Dictionary here. This
	# is NOT MappableContent.toString() (ctype,
	# `return name;` -- N1784): a different class,
	# a different return. This slice ports ONLY
	# toString: it does not touch previewFile() /
	# cacheFile() (the other two N2595 methods).

	var file_path: String = "maps/custom/my-map.msav"
	var tags_string: String = "{name=My Map, author=Tester}"

	# The rendering includes the file path.
	var custom_result: Dictionary = map_state.source_map_to_string_state(file_path, true, tags_string)
	proof["to_string_includes_file_path"] = str(custom_result.get("to_string")).contains("file='maps/custom/my-map.msav'")

	# custom=true renders lowercase "true".
	proof["to_string_custom_true_lowercase"] = str(custom_result.get("to_string")).contains(", custom=true,")

	# custom=false renders lowercase "false".
	var plain_result: Dictionary = map_state.source_map_to_string_state(file_path, false, tags_string)
	proof["to_string_custom_false_lowercase"] = str(plain_result.get("to_string")).contains(", custom=false,")

	# The rendering includes the precomputed tags
	# string verbatim.
	proof["to_string_includes_tags_string"] = str(custom_result.get("to_string")).contains("tags={name=My Map, author=Tester}")

	# The result carries exactly the one envelope key.
	proof["to_string_returns_one_key_envelope"] = custom_result.size() == 1 and custom_result.has("to_string")

	# The value is a real String, not a Dictionary.
	proof["to_string_returns_string"] = typeof(custom_result.get("to_string")) == TYPE_STRING

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_to_string_state(file_path, true, tags_string)
	proof["to_string_deterministic"] = again == custom_result

	# The result carries the to_string key.
	proof["to_string_result_has_to_string_key"] = custom_result.has("to_string")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

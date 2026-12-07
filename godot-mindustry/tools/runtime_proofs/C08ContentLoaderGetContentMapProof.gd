extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.getContentMap() (N2607):
	# ContentLoader.getContentMap() (ContentLoader.java:218-220):
	#     public Seq<Content>[] getContentMap(){
	#         return contentMap;
	#     }
	# A one-line passthrough: the frame carries the
	# whole contentMap (Seq<Content>[] at
	# ContentLoader.java:29, indexed by
	# ContentType.ordinal()) as a precomputed
	# flattened Array -- one entry per type, each an
	# Array of content identifiers in id order.
	# Java returns the reference, not a copy, so
	# the GD function returns the input Array
	# itself (alias -- mutating it mutates the
	# frame, the N2558 getBy precedent). TRAP
	# (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of
	# the first zero constant in the file -- this
	# proof uses no float literal at all (all
	# values are strings or arrays).
	var content_map: Array = [["copper", "lead"], ["stone-wall"], ["standard-bullet"]]

	# The frame Array itself is returned.
	proof["get_content_map_returns_frame"] = (
		registry_state.source_content_loader_get_content_map_state(content_map)["content_map"] == content_map
	)

	# The result is the one-key envelope
	# {"content_map": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_get_content_map_state(content_map)
	proof["get_content_map_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("content_map")
		and envelope["content_map"] == content_map
	)

	# An empty map passes through unchanged.
	proof["get_content_map_empty_array"] = (
		registry_state.source_content_loader_get_content_map_state([])["content_map"] == []
	)

	# Alias: mutating the returned inner Array
	# mutates the frame (Java returns the
	# reference, not a copy).
	var frame: Array = [["copper"], ["stone-wall"]]
	var returned: Dictionary = registry_state.source_content_loader_get_content_map_state(frame)
	(returned["content_map"][0] as Array).append("lead")
	proof["get_content_map_alias_mutation"] = (
		frame[0].size() == 2
		and frame[0][1] == "lead"
	)

	# Element order is preserved (id order per
	# type, type order by ordinal).
	proof["get_content_map_preserves_order"] = (
		registry_state.source_content_loader_get_content_map_state([["a"], ["b"], ["c"]])["content_map"] == [["a"], ["b"], ["c"]]
	)

	# Nested per-type Arrays are preserved as
	# Arrays, not flattened further.
	var nested: Dictionary = registry_state.source_content_loader_get_content_map_state(content_map)
	proof["get_content_map_nested_arrays"] = (
		nested["content_map"][0] is Array
		and nested["content_map"][1] is Array
		and nested["content_map"][2] is Array
		and nested["content_map"][0] == ["copper", "lead"]
	)

	# The size is the number of per-type entries.
	proof["get_content_map_size"] = (
		registry_state.source_content_loader_get_content_map_state(content_map)["content_map"].size() == 3
		and registry_state.source_content_loader_get_content_map_state([])["content_map"].size() == 0
	)

	# The first entry is the item Seq (ordinal 0).
	proof["get_content_map_first_entry"] = (
		registry_state.source_content_loader_get_content_map_state(content_map)["content_map"][0] == ["copper", "lead"]
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderGetContentMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

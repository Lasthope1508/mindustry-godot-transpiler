extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.block(String) (N2597):
	# ContentLoader.block(String) (ContentLoader.java:292-294):
	#     public Block block(String name){
	#         return getByName(ContentType.block, name);
	#     }
	# A pure delegate into getByName (N2554) with the
	# type fixed to ContentType.block (ordinal 1,
	# ctype/ContentType.java declares block=1, the
	# second declared constant). NO logic is copied:
	# the null-name guard, the null-map guard, the
	# block-only fallback and the map lookup all live
	# in source_content_loader_get_by_name_state. The
	# proof drives the delegate with synthetic frames
	# (no live game state) through every callee
	# branch, and pins that the type is fixed to
	# block -- stone-wall resolves to the first BLOCK
	# (stone-wall), never the first item (copper) or
	# the first liquid (water). TRAP (the ONLY
	# delegate the fallback applies to): the callee
	# remaps the name through the legacy-name table
	# BEFORE the lookup when the type is block --
	# water becomes shallow-water, craters becomes
	# crater-stone, slag becomes molten-slag
	# (SaveFileReader.java:70-76); a name absent
	# from the table keeps itself. TRAP (Godot 4.6.2,
	# the N2492 lesson): float zero constants in one
	# script all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are strings).
	# Frame layout: name_map is the per-type
	# contentNameMap entry for block (a Dictionary
	# name -> content identifier); fallback_map is
	# the static modContentNameMap
	# (SaveFileReader.java:70), a Dictionary of
	# legacy -> current block names, passed in as a
	# precomputed input and consulted for block --
	# this delegate fixes the type to ordinal 1, so
	# the fallback ALWAYS applies here.
	var fallback_map: Dictionary = {"water": "shallow-water", "craters": "crater-stone", "slag": "molten-slag"}
	var block_map: Dictionary = {"stone-wall": "stone-wall-block", "copper-wall": "copper-wall-block", "duo": "duo-block", "shallow-water": "shallow-water-block", "crater-stone": "crater-stone-block", "molten-slag": "molten-slag-block"}

	# Normal branch: a name in the block map returns
	# the block itself (passthrough). The type is
	# fixed to block -- stone-wall is the first BLOCK,
	# not the first item or liquid.
	proof["block_string_normal_branch"] = (
		registry_state.source_content_loader_block_string_state("stone-wall", block_map, fallback_map)["content"] == "stone-wall-block"
		and registry_state.source_content_loader_block_string_state("copper-wall", block_map, fallback_map)["content"] == "copper-wall-block"
		and registry_state.source_content_loader_block_string_state("duo", block_map, fallback_map)["content"] == "duo-block"
	)

	# A null name returns null before anything else
	# -- even before touching the map.
	proof["block_string_null_name_is_null"] = (
		registry_state.source_content_loader_block_string_state(null, block_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_block_string_state(null, null, fallback_map)["content"] == null
	)

	# A null per-type map returns null, in its own
	# branch after the name check.
	proof["block_string_null_map_is_null"] = (
		registry_state.source_content_loader_block_string_state("stone-wall", null, fallback_map)["content"] == null
		and registry_state.source_content_loader_block_string_state("copper-wall", null, fallback_map)["content"] == null
	)

	# For ContentType.block the fallback ALWAYS
	# applies: water is remapped to shallow-water
	# before the lookup (found in the block map as
	# shallow-water-block), craters to crater-stone,
	# slag to molten-slag. Had the fallback not
	# applied, water would have missed the map.
	proof["block_string_block_fallback_applies"] = (
		registry_state.source_content_loader_block_string_state("water", block_map, fallback_map)["content"] == "shallow-water-block"
		and registry_state.source_content_loader_block_string_state("craters", block_map, fallback_map)["content"] == "crater-stone-block"
		and registry_state.source_content_loader_block_string_state("slag", block_map, fallback_map)["content"] == "molten-slag-block"
	)

	# A name absent from the fallback table keeps
	# itself (get(name, name)) and is looked up
	# unchanged -- copper-wall is found directly,
	# while an unknown name stays unknown and the
	# map lookup returns null.
	proof["block_string_fallback_missing_keeps_name"] = (
		registry_state.source_content_loader_block_string_state("copper-wall", block_map, fallback_map)["content"] == "copper-wall-block"
		and registry_state.source_content_loader_block_string_state("unknown-thing", block_map, fallback_map)["content"] == null
	)

	# A name absent from the per-type map returns
	# null (ObjectMap.get default) -- including the
	# empty name, which is a valid String but no
	# block is registered under it.
	proof["block_string_missing_name_is_null"] = (
		registry_state.source_content_loader_block_string_state("missing", block_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_block_string_state("", block_map, fallback_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["block_string_returns_content_passthrough"] = (
		registry_state.source_content_loader_block_string_state("stone-wall", block_map, fallback_map)["content"] == block_map["stone-wall"]
		and registry_state.source_content_loader_block_string_state("water", block_map, fallback_map)["content"] == block_map["shallow-water"]
		and registry_state.source_content_loader_block_string_state("copper-wall", block_map, fallback_map)["content"] == block_map["copper-wall"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_block_string_state("stone-wall", block_map, fallback_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_block_string_state("missing", block_map, fallback_map)
	proof["block_string_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("content")
		and envelope["content"] is String
		and null_envelope.size() == 1
		and null_envelope.has("content")
		and null_envelope["content"] == null
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderBlockStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

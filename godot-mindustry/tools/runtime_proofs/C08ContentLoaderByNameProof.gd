extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.byName(String) (N2555):
	# ContentLoader.byName(String) (ContentLoader.java:214-216):
	#     /** @return the last registered content with the specified name. Note that the content loader makes no attempt to resolve name conflicts. This method can be unreliable. */
	#     public @Nullable MappableContent byName(String name){
	#         return nameMap.get(name);
	#     }
	# A pure lookup on the frame: name_map is the
	# global nameMap (ContentLoader.java:30,
	# ObjectMap<String, MappableContent>, every
	# content type in one map), modeled as a
	# Dictionary name -> content identifier, passed
	# in as a precomputed input. The proof drives
	# the function with synthetic frames (no live
	# game state) and pins every branch.
	# TRAP (no null-check): Java calls
	# nameMap.get(name) directly -- a null name
	# returns null because no null key is ever put
	# in the map, NOT because of a guard, so the GD
	# function keeps no guard. TRAP (no fallback):
	# unlike getByName (N2554), byName never
	# consults the legacy-name fallback -- a legacy
	# name like "water" returns null when it is
	# absent from nameMap. TRAP (unreliable): the
	# Java docstring warns the method "can be
	# unreliable" -- it makes no attempt to resolve
	# name conflicts; the last registered content
	# with a name wins (nameMap.put overwrites),
	# and that is a property of the precomputed
	# frame, not of this function. TRAP (global
	# map): nameMap holds every content type in
	# one map -- a block name and an item name both
	# resolve through the same lookup, with no type
	# distinction. TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script
	# all take the sign of the first zero constant
	# in the file -- this proof uses no float
	# literal at all (all values are ints or
	# strings).

	# The global name map: block and item contents
	# share one map, with no type distinction.
	var name_map: Dictionary = {"copper": "copper-item", "copper-block": "copper-block", "shallow-water": "shallow-water-block", "lead": "lead-item"}
	var empty_map: Dictionary = {}

	# A null name returns null -- with no guard in
	# the function, because no null key is ever
	# put in the map.
	proof["by_name_null_name_returns_null"] = (
		registry_state.source_content_loader_by_name_state(null, name_map)["content"] == null
		and registry_state.source_content_loader_by_name_state(null, empty_map)["content"] == null
	)

	# A name absent from the global map returns
	# null (ObjectMap.get default).
	proof["by_name_missing_name_returns_null"] = (
		registry_state.source_content_loader_by_name_state("missing", name_map)["content"] == null
		and registry_state.source_content_loader_by_name_state("missing", empty_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["by_name_returns_content_passthrough"] = (
		registry_state.source_content_loader_by_name_state("copper", name_map)["content"] == name_map["copper"]
		and registry_state.source_content_loader_by_name_state("copper-block", name_map)["content"] == name_map["copper-block"]
		and registry_state.source_content_loader_by_name_state("lead", name_map)["content"] == name_map["lead"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_by_name_state("copper", name_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_by_name_state("missing", name_map)
	proof["by_name_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("content")
		and envelope["content"] is String
		and null_envelope.size() == 1
		and null_envelope.has("content")
		and null_envelope["content"] == null
	)

	# No block fallback: unlike getByName (N2554),
	# byName never consults the legacy-name table --
	# "water" is a legacy block name that the
	# fallback would remap, but here it is absent
	# from nameMap and returns null, as does
	# "craters".
	proof["by_name_no_block_fallback"] = (
		registry_state.source_content_loader_by_name_state("water", name_map)["content"] == null
		and registry_state.source_content_loader_by_name_state("craters", name_map)["content"] == null
	)

	# Last registration wins: the frame is built
	# by successive puts, and a duplicate key keeps
	# the last value -- the Java docstring's "can
	# be unreliable" (name conflicts are not
	# resolved). The function itself only looks
	# the name up.
	var dup_map: Dictionary = {"copper": "copper-item-first"}
	dup_map["copper"] = "copper-item-last"
	proof["by_name_last_registration_wins"] = (
		registry_state.source_content_loader_by_name_state("copper", dup_map)["content"] == "copper-item-last"
	)

	# Cross-type lookup: a block name and an item
	# name both resolve through the same global
	# map, with no type distinction.
	proof["by_name_cross_type_lookup"] = (
		registry_state.source_content_loader_by_name_state("copper-block", name_map)["content"] == "copper-block"
		and registry_state.source_content_loader_by_name_state("copper", name_map)["content"] == "copper-item"
		and registry_state.source_content_loader_by_name_state("shallow-water", name_map)["content"] == "shallow-water-block"
	)

	# An empty name is just an absent name -- it
	# returns null (no null-check, no special
	# case, no fallback).
	proof["by_name_empty_name_returns_null"] = (
		registry_state.source_content_loader_by_name_state("", name_map)["content"] == null
		and registry_state.source_content_loader_by_name_state("", empty_map)["content"] == null
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderByNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

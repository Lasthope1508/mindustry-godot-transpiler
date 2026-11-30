extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.getByName(ContentType, String) (N2554):
	# ContentLoader.getByName(ContentType, String) (ContentLoader.java:228-240):
	#     public <T extends MappableContent> T getByName(ContentType type, String name){
	#         if(name == null) return null;
	#         var map = contentNameMap[type.ordinal()];
	#         if(map == null) return null;
	#         //load fallbacks
	#         if(type == ContentType.block){
	#             name = SaveVersion.modContentNameMap.get(name, name);
	#         }
	#         return (T)map.get(name);
	#     }
	# A pure lookup on the frame: name_map is the
	# per-type contentNameMap entry (a Dictionary
	# name -> content identifier, or null when the
	# per-type map is absent); fallback_map is the
	# static modContentNameMap (SaveFileReader.java:70),
	# a Dictionary of legacy -> current block names,
	# passed in as a precomputed input. The proof
	# drives the function with synthetic frames (no
	# live game state) and pins every branch.
	# TRAP (null name): name == null returns null
	# BEFORE anything else, even before touching
	# the map. TRAP (null map): a null per-type map
	# returns null, a separate branch after the name
	# check. TRAP (fallback): the legacy-name
	# fallback applies ONLY when type ==
	# ContentType.block (ordinal 1) -- other types
	# never consult the fallback even when the name
	# is in the table. TRAP (default keeps name):
	# modContentNameMap.get(name, name) keeps the
	# name itself when absent from the table -- it
	# never returns null. TRAP (missing name): a
	# name absent from the per-type map returns null
	# (ObjectMap.get default). TRAP (Godot 4.6.2,
	# the N2492 lesson): float zero constants in
	# one script all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are ints or
	# strings).

	# ContentType ordinals follow the declaration
	# order in ctype/ContentType.java (item=0,
	# block=1).
	var item_ordinal: int = 0
	var block_ordinal: int = 1
	var fallback_map: Dictionary = {"water": "shallow-water", "craters": "crater-stone"}
	var block_map: Dictionary = {"shallow-water": "shallow-water-block", "copper": "copper-block", "crater-stone": "crater-stone-block"}
	var item_map: Dictionary = {"water": "water-item", "copper": "copper-item"}

	# A null name returns null before anything else
	# -- for block, item, and even a null map.
	proof["get_by_name_null_name_returns_null"] = (
		registry_state.source_content_loader_get_by_name_state(block_ordinal, null, block_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_get_by_name_state(item_ordinal, null, item_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_get_by_name_state(block_ordinal, null, null, fallback_map)["content"] == null
	)

	# A null per-type map returns null, in its own
	# branch after the name check.
	proof["get_by_name_null_map_returns_null"] = (
		registry_state.source_content_loader_get_by_name_state(block_ordinal, "copper", null, fallback_map)["content"] == null
		and registry_state.source_content_loader_get_by_name_state(item_ordinal, "copper", null, fallback_map)["content"] == null
	)

	# For ContentType.block, a legacy name is
	# remapped through the fallback table before
	# the lookup ("water" -> "shallow-water").
	proof["get_by_name_block_fallback_applies"] = (
		registry_state.source_content_loader_get_by_name_state(block_ordinal, "water", block_map, fallback_map)["content"] == "shallow-water-block"
		and registry_state.source_content_loader_get_by_name_state(block_ordinal, "craters", block_map, fallback_map)["content"] == "crater-stone-block"
	)

	# For a non-block type the fallback is never
	# consulted: "water" stays "water" (found in
	# the item map as-is), and "craters" is not
	# remapped either (absent from the item map).
	proof["get_by_name_non_block_no_fallback"] = (
		registry_state.source_content_loader_get_by_name_state(item_ordinal, "water", item_map, fallback_map)["content"] == "water-item"
		and registry_state.source_content_loader_get_by_name_state(item_ordinal, "craters", item_map, fallback_map)["content"] == null
	)

	# A name absent from the fallback table keeps
	# itself (get(name, name)) and is looked up
	# unchanged -- "copper" is found directly,
	# while an unknown name stays unknown and the
	# map lookup returns null.
	proof["get_by_name_fallback_missing_keeps_name"] = (
		registry_state.source_content_loader_get_by_name_state(block_ordinal, "copper", block_map, fallback_map)["content"] == "copper-block"
		and registry_state.source_content_loader_get_by_name_state(block_ordinal, "unknown-thing", block_map, fallback_map)["content"] == null
	)

	# A name absent from the per-type map returns
	# null (ObjectMap.get default).
	proof["get_by_name_missing_name_returns_null"] = (
		registry_state.source_content_loader_get_by_name_state(block_ordinal, "missing", block_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_get_by_name_state(item_ordinal, "missing", item_map, fallback_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["get_by_name_returns_content_passthrough"] = (
		registry_state.source_content_loader_get_by_name_state(block_ordinal, "copper", block_map, fallback_map)["content"] == block_map["copper"]
		and registry_state.source_content_loader_get_by_name_state(item_ordinal, "copper", item_map, fallback_map)["content"] == item_map["copper"]
		and registry_state.source_content_loader_get_by_name_state(block_ordinal, "water", block_map, fallback_map)["content"] == block_map["shallow-water"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_get_by_name_state(block_ordinal, "copper", block_map, fallback_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_get_by_name_state(block_ordinal, "missing", block_map, fallback_map)
	proof["get_by_name_returns_one_key_envelope"] = (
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
	proof_state.write_proof("C08ContentLoaderGetByNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

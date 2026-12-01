extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.item(String) (N2564):
	# ContentLoader.item(String) (ContentLoader.java:304-306):
	#     public Item item(String name){
	#         return getByName(ContentType.item, name);
	#     }
	# A pure delegate into getByName (N2554) with the
	# type fixed to ContentType.item (ordinal 0,
	# ctype/ContentType.java declares item=0, the
	# first declared constant). NO logic is copied:
	# the null-name guard, the null-map guard, the
	# block-only fallback and the map lookup all live
	# in source_content_loader_get_by_name_state. The
	# proof drives the delegate with synthetic frames
	# (no live game state) through every callee
	# branch, and pins that the type is fixed to
	# item -- "copper" resolves to the first ITEM
	# ("copper"), never the first block
	# ("stone-wall") or the first liquid ("water").
	# TRAP (inherited name semantics): name == null
	# returns null before anything else; a null
	# per-type map returns null; the legacy-name
	# fallback applies ONLY when type ==
	# ContentType.block -- here the type is always
	# item, so the fallback NEVER applies (unlike
	# block(String), where it always applies); a name
	# absent from the fallback keeps itself, and a
	# name absent from the per-type map returns null.
	# TRAP (no fallback): "water" stays "water" and
	# resolves through the item map, never remapped
	# to "shallow-water". TRAP (Godot 4.6.2, the
	# N2492 lesson): float zero constants in one
	# script all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are strings).
	# Frame layout: name_map is the per-type
	# contentNameMap entry for item (a Dictionary
	# name -> content identifier); fallback_map is
	# the static modContentNameMap
	# (SaveFileReader.java:70), a Dictionary of
	# legacy -> current block names, passed in as a
	# precomputed input and never consulted for item.
	var fallback_map: Dictionary = {"water": "shallow-water", "craters": "crater-stone"}
	var item_map: Dictionary = {"copper": "copper-item", "lead": "lead-item", "water": "water-item"}

	# Normal branch: a name in the item map returns
	# the item itself (passthrough). The type is
	# fixed to item -- "copper" is the first ITEM,
	# not the first block or liquid.
	proof["item_string_normal_branch"] = (
		registry_state.source_content_loader_item_string_state("copper", item_map, fallback_map)["content"] == "copper-item"
		and registry_state.source_content_loader_item_string_state("lead", item_map, fallback_map)["content"] == "lead-item"
		and registry_state.source_content_loader_item_string_state("water", item_map, fallback_map)["content"] == "water-item"
	)

	# A null name returns null before anything else
	# -- even before touching the map.
	proof["item_string_null_name_is_null"] = (
		registry_state.source_content_loader_item_string_state(null, item_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_item_string_state(null, null, fallback_map)["content"] == null
	)

	# A null per-type map returns null, in its own
	# branch after the name check.
	proof["item_string_null_map_is_null"] = (
		registry_state.source_content_loader_item_string_state("copper", null, fallback_map)["content"] == null
		and registry_state.source_content_loader_item_string_state("lead", null, fallback_map)["content"] == null
	)

	# For ContentType.item the fallback is never
	# consulted: "water" stays "water" (found in
	# the item map as-is), and "craters" is not
	# remapped either (absent from the item map).
	# Had the fallback applied, "water" would have
	# become "shallow-water" and missed the map.
	proof["item_string_no_block_fallback"] = (
		registry_state.source_content_loader_item_string_state("water", item_map, fallback_map)["content"] == "water-item"
		and registry_state.source_content_loader_item_string_state("craters", item_map, fallback_map)["content"] == null
	)

	# A name absent from the fallback table keeps
	# itself (get(name, name)) and is looked up
	# unchanged -- "copper" is found directly,
	# while an unknown name stays unknown and the
	# map lookup returns null.
	proof["item_string_fallback_missing_keeps_name"] = (
		registry_state.source_content_loader_item_string_state("copper", item_map, fallback_map)["content"] == "copper-item"
		and registry_state.source_content_loader_item_string_state("unknown-thing", item_map, fallback_map)["content"] == null
	)

	# A name absent from the per-type map returns
	# null (ObjectMap.get default) -- including the
	# empty name, which is a valid String but no
	# item is registered under it.
	proof["item_string_missing_name_is_null"] = (
		registry_state.source_content_loader_item_string_state("missing", item_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_item_string_state("", item_map, fallback_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["item_string_returns_content_passthrough"] = (
		registry_state.source_content_loader_item_string_state("copper", item_map, fallback_map)["content"] == item_map["copper"]
		and registry_state.source_content_loader_item_string_state("lead", item_map, fallback_map)["content"] == item_map["lead"]
		and registry_state.source_content_loader_item_string_state("water", item_map, fallback_map)["content"] == item_map["water"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_item_string_state("copper", item_map, fallback_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_item_string_state("missing", item_map, fallback_map)
	proof["item_string_returns_one_key_envelope"] = (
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
	proof_state.write_proof("C08ContentLoaderItemStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

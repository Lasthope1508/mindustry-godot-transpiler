extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.statusEffect(String) (N2567):
	# ContentLoader.statusEffect(String) (ContentLoader.java:332-334):
	#     public StatusEffect statusEffect(String name){
	#         return getByName(ContentType.status, name);
	#     }
	# A pure delegate into getByName (N2554) with the
	# type fixed to ContentType.status (ordinal 5,
	# ctype/ContentType.java:16 declares status as
	# the sixth constant: item=0, block=1,
	# mech_UNUSED=2, bullet=3, liquid=4, status=5).
	# NO logic is copied: the null-name guard, the
	# null-map guard, the block-only fallback and the
	# map lookup all live in
	# source_content_loader_get_by_name_state. The
	# proof drives the delegate with synthetic frames
	# (no live game state) through every callee
	# branch, and pins that the type is fixed to
	# status -- "burning" resolves to the first
	# STATUS ("burning"), never the first item
	# ("copper") or the first block ("stone-wall").
	# TRAP (inherited name semantics): name == null
	# returns null before anything else; a null
	# per-type map returns null; the legacy-name
	# fallback applies ONLY when type ==
	# ContentType.block -- here the type is always
	# status, so the fallback NEVER applies (unlike
	# block(String), where it always applies); a name
	# absent from the fallback keeps itself, and a
	# name absent from the per-type map returns null.
	# TRAP (no fallback): "water" stays "water" and
	# resolves through the status map, never remapped
	# to "shallow-water". TRAP (no overload):
	# statusEffect has NO int overload, so no
	# `_string` suffix is needed. TRAP (Godot 4.6.2,
	# the N2492 lesson): float zero constants in one
	# script all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are strings).
	# Frame layout: name_map is the per-type
	# contentNameMap entry for status (a Dictionary
	# name -> content identifier); fallback_map is
	# the static modContentNameMap
	# (SaveFileReader.java:70), a Dictionary of
	# legacy -> current block names, passed in as a
	# precomputed input and never consulted for status.
	var fallback_map: Dictionary = {"water": "shallow-water", "craters": "crater-stone"}
	var status_map: Dictionary = {"burning": "burning-effect", "freezing": "freezing-effect", "wet": "wet-effect", "water": "water-effect"}

	# Normal branch: a name in the status map returns
	# the status effect itself (passthrough). The type
	# is fixed to status -- "burning" is the first
	# STATUS, not the first item or block. Names are
	# real StatusEffects.java fields (burning,
	# freezing, wet -- StatusEffects.java:14).
	proof["status_effect_normal_branch"] = (
		registry_state.source_content_loader_status_effect_state("burning", status_map, fallback_map)["content"] == "burning-effect"
		and registry_state.source_content_loader_status_effect_state("freezing", status_map, fallback_map)["content"] == "freezing-effect"
		and registry_state.source_content_loader_status_effect_state("wet", status_map, fallback_map)["content"] == "wet-effect"
	)

	# A null name returns null before anything else
	# -- even before touching the map.
	proof["status_effect_null_name_is_null"] = (
		registry_state.source_content_loader_status_effect_state(null, status_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_status_effect_state(null, null, fallback_map)["content"] == null
	)

	# A null per-type map returns null, in its own
	# branch after the name check.
	proof["status_effect_null_map_is_null"] = (
		registry_state.source_content_loader_status_effect_state("burning", null, fallback_map)["content"] == null
		and registry_state.source_content_loader_status_effect_state("freezing", null, fallback_map)["content"] == null
	)

	# For ContentType.status the fallback is never
	# consulted: "water" stays "water" (found in
	# the status map as-is), and "craters" is not
	# remapped either (absent from the status map).
	# Had the fallback applied, "water" would have
	# become "shallow-water" and missed the map.
	proof["status_effect_no_block_fallback"] = (
		registry_state.source_content_loader_status_effect_state("water", status_map, fallback_map)["content"] == "water-effect"
		and registry_state.source_content_loader_status_effect_state("craters", status_map, fallback_map)["content"] == null
	)

	# A name absent from the fallback table keeps
	# itself (get(name, name)) and is looked up
	# unchanged -- "burning" is found directly,
	# while an unknown name stays unknown and the
	# map lookup returns null.
	proof["status_effect_fallback_missing_keeps_name"] = (
		registry_state.source_content_loader_status_effect_state("burning", status_map, fallback_map)["content"] == "burning-effect"
		and registry_state.source_content_loader_status_effect_state("unknown-thing", status_map, fallback_map)["content"] == null
	)

	# A name absent from the per-type map returns
	# null (ObjectMap.get default) -- including the
	# empty name, which is a valid String but no
	# status effect is registered under it.
	proof["status_effect_missing_name_is_null"] = (
		registry_state.source_content_loader_status_effect_state("missing", status_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_status_effect_state("", status_map, fallback_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["status_effect_returns_content_passthrough"] = (
		registry_state.source_content_loader_status_effect_state("burning", status_map, fallback_map)["content"] == status_map["burning"]
		and registry_state.source_content_loader_status_effect_state("freezing", status_map, fallback_map)["content"] == status_map["freezing"]
		and registry_state.source_content_loader_status_effect_state("wet", status_map, fallback_map)["content"] == status_map["wet"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_status_effect_state("burning", status_map, fallback_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_status_effect_state("missing", status_map, fallback_map)
	proof["status_effect_returns_one_key_envelope"] = (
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
	proof_state.write_proof("C08ContentLoaderStatusEffectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

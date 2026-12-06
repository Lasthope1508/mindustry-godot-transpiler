extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.unitStance(String) (N2597):
	# ContentLoader.unitStance(String)
	# (ContentLoader.java:380-382):
	#     public UnitStance unitStance(String name){
	#         return getByName(ContentType.unitStance, name);
	#     }
	# A pure delegate into getByName (N2554) with the
	# type fixed to ContentType.unitStance (ordinal 17,
	# ctype/ContentType.java declares unitStance=17,
	# the last declared constant). NO logic is copied:
	# the null-name guard, the null-map guard, the
	# block-only fallback and the map lookup all live
	# in source_content_loader_get_by_name_state. The
	# proof drives the delegate with synthetic frames
	# (no live game state) through every callee
	# branch, and pins that the type is fixed to
	# unitStance -- stop resolves to the first STANCE
	# (stop), never the first unit (dagger) or the
	# first block (stone-wall). TRAP (inherited name
	# semantics): name == null returns null before
	# anything else; a null per-type map returns null;
	# the legacy-name fallback applies ONLY when type
	# == ContentType.block -- here the type is always
	# unitStance, so the fallback NEVER applies (unlike
	# block(String), where it always applies); a name
	# absent from the fallback keeps itself, and a name
	# absent from the per-type map returns null.
	# TRAP (no fallback): water stays water and
	# resolves through the unitStance map, never
	# remapped to shallow-water. TRAP (Godot 4.6.2,
	# the N2492 lesson): float zero constants in one
	# script all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are strings).
	# Frame layout: name_map is the per-type
	# contentNameMap entry for unitStance (a
	# Dictionary name -> content identifier);
	# fallback_map is the static modContentNameMap
	# (SaveFileReader.java:70), a Dictionary of
	# legacy -> current block names, passed in as a
	# precomputed input and never consulted for
	# unitStance.
	var fallback_map: Dictionary = {"water": "shallow-water", "craters": "crater-stone"}
	var stance_map: Dictionary = {"stop": "stop-stance", "holdfire": "holdfire-stance", "patrol": "patrol-stance", "holdposition": "holdposition-stance", "water": "water-stance"}

	# Normal branch: a name in the stance map
	# returns the stance itself (passthrough). The
	# type is fixed to unitStance -- stop is the
	# first STANCE, not the first unit or block.
	proof["unit_stance_string_normal_branch"] = (
		registry_state.source_content_loader_unit_stance_string_state("stop", stance_map, fallback_map)["content"] == "stop-stance"
		and registry_state.source_content_loader_unit_stance_string_state("holdfire", stance_map, fallback_map)["content"] == "holdfire-stance"
		and registry_state.source_content_loader_unit_stance_string_state("patrol", stance_map, fallback_map)["content"] == "patrol-stance"
	)

	# A null name returns null before anything else
	# -- even before touching the map.
	proof["unit_stance_string_null_name_is_null"] = (
		registry_state.source_content_loader_unit_stance_string_state(null, stance_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_unit_stance_string_state(null, null, fallback_map)["content"] == null
	)

	# A null per-type map returns null, in its own
	# branch after the name check.
	proof["unit_stance_string_null_map_is_null"] = (
		registry_state.source_content_loader_unit_stance_string_state("stop", null, fallback_map)["content"] == null
		and registry_state.source_content_loader_unit_stance_string_state("holdfire", null, fallback_map)["content"] == null
	)

	# For ContentType.unitStance the fallback is
	# never consulted: water stays water (found in
	# the stance map as-is), and craters is not
	# remapped either (absent from the stance map).
	# Had the fallback applied, water would have
	# become shallow-water and missed the map.
	proof["unit_stance_string_no_block_fallback"] = (
		registry_state.source_content_loader_unit_stance_string_state("water", stance_map, fallback_map)["content"] == "water-stance"
		and registry_state.source_content_loader_unit_stance_string_state("craters", stance_map, fallback_map)["content"] == null
	)

	# A name absent from the fallback table keeps
	# itself (get(name, name)) and is looked up
	# unchanged -- stop is found directly, while
	# an unknown name stays unknown and the map
	# lookup returns null.
	proof["unit_stance_string_fallback_missing_keeps_name"] = (
		registry_state.source_content_loader_unit_stance_string_state("stop", stance_map, fallback_map)["content"] == "stop-stance"
		and registry_state.source_content_loader_unit_stance_string_state("unknown-thing", stance_map, fallback_map)["content"] == null
	)

	# A name absent from the per-type map returns
	# null (ObjectMap.get default) -- including the
	# empty name, which is a valid String but no
	# stance is registered under it.
	proof["unit_stance_string_missing_name_is_null"] = (
		registry_state.source_content_loader_unit_stance_string_state("missing", stance_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_unit_stance_string_state("", stance_map, fallback_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["unit_stance_string_returns_content_passthrough"] = (
		registry_state.source_content_loader_unit_stance_string_state("stop", stance_map, fallback_map)["content"] == stance_map["stop"]
		and registry_state.source_content_loader_unit_stance_string_state("holdfire", stance_map, fallback_map)["content"] == stance_map["holdfire"]
		and registry_state.source_content_loader_unit_stance_string_state("water", stance_map, fallback_map)["content"] == stance_map["water"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_unit_stance_string_state("stop", stance_map, fallback_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_unit_stance_string_state("missing", stance_map, fallback_map)
	proof["unit_stance_string_returns_one_key_envelope"] = (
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
	proof_state.write_proof("C08ContentLoaderUnitStanceStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

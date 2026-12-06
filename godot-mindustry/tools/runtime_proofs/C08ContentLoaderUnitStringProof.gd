extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.unit(String) (N2597):
	# ContentLoader.unit(String) (ContentLoader.java:352-354):
	#     public UnitType unit(String name){
	#         return getByName(ContentType.unit, name);
	#     }
	# A pure delegate into getByName (N2554) with the
	# type fixed to ContentType.unit (ordinal 6,
	# ctype/ContentType.java declares unit=6, the
	# seventh declared constant). NO logic is copied:
	# the null-name guard, the null-map guard, the
	# block-only fallback and the map lookup all live
	# in source_content_loader_get_by_name_state. The
	# proof drives the delegate with synthetic frames
	# (no live game state) through every callee
	# branch, and pins that the type is fixed to
	# unit -- dagger resolves to the first UNIT
	# (dagger), never the first item (copper) or the
	# first block (stone-wall). TRAP (inherited name
	# semantics): name == null returns null before
	# anything else; a null per-type map returns null;
	# the legacy-name fallback applies ONLY when type
	# == ContentType.block -- here the type is always
	# unit, so the fallback NEVER applies (unlike
	# block(String), where it always applies); a name
	# absent from the fallback keeps itself, and a name
	# absent from the per-type map returns null.
	# TRAP (no fallback): water stays water and
	# resolves through the unit map, never remapped to
	# shallow-water. TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script all
	# take the sign of the first zero constant in the
	# file -- this proof uses no float literal at all
	# (all values are strings). Frame layout: name_map
	# is the per-type contentNameMap entry for unit (a
	# Dictionary name -> content identifier);
	# fallback_map is the static modContentNameMap
	# (SaveFileReader.java:70), a Dictionary of
	# legacy -> current block names, passed in as a
	# precomputed input and never consulted for unit.
	var fallback_map: Dictionary = {"water": "shallow-water", "craters": "crater-stone"}
	var unit_map: Dictionary = {"dagger": "dagger-unit", "mace": "mace-unit", "fortress": "fortress-unit", "water": "water-unit"}

	# Normal branch: a name in the unit map returns
	# the unit itself (passthrough). The type is
	# fixed to unit -- dagger is the first UNIT, not
	# the first item or block.
	proof["unit_string_normal_branch"] = (
		registry_state.source_content_loader_unit_string_state("dagger", unit_map, fallback_map)["content"] == "dagger-unit"
		and registry_state.source_content_loader_unit_string_state("mace", unit_map, fallback_map)["content"] == "mace-unit"
		and registry_state.source_content_loader_unit_string_state("fortress", unit_map, fallback_map)["content"] == "fortress-unit"
	)

	# A null name returns null before anything else
	# -- even before touching the map.
	proof["unit_string_null_name_is_null"] = (
		registry_state.source_content_loader_unit_string_state(null, unit_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_unit_string_state(null, null, fallback_map)["content"] == null
	)

	# A null per-type map returns null, in its own
	# branch after the name check.
	proof["unit_string_null_map_is_null"] = (
		registry_state.source_content_loader_unit_string_state("dagger", null, fallback_map)["content"] == null
		and registry_state.source_content_loader_unit_string_state("mace", null, fallback_map)["content"] == null
	)

	# For ContentType.unit the fallback is never
	# consulted: water stays water (found in the
	# unit map as-is), and craters is not remapped
	# either (absent from the unit map). Had the
	# fallback applied, water would have become
	# shallow-water and missed the map.
	proof["unit_string_no_block_fallback"] = (
		registry_state.source_content_loader_unit_string_state("water", unit_map, fallback_map)["content"] == "water-unit"
		and registry_state.source_content_loader_unit_string_state("craters", unit_map, fallback_map)["content"] == null
	)

	# A name absent from the fallback table keeps
	# itself (get(name, name)) and is looked up
	# unchanged -- dagger is found directly, while
	# an unknown name stays unknown and the map
	# lookup returns null.
	proof["unit_string_fallback_missing_keeps_name"] = (
		registry_state.source_content_loader_unit_string_state("dagger", unit_map, fallback_map)["content"] == "dagger-unit"
		and registry_state.source_content_loader_unit_string_state("unknown-thing", unit_map, fallback_map)["content"] == null
	)

	# A name absent from the per-type map returns
	# null (ObjectMap.get default) -- including the
	# empty name, which is a valid String but no
	# unit is registered under it.
	proof["unit_string_missing_name_is_null"] = (
		registry_state.source_content_loader_unit_string_state("missing", unit_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_unit_string_state("", unit_map, fallback_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["unit_string_returns_content_passthrough"] = (
		registry_state.source_content_loader_unit_string_state("dagger", unit_map, fallback_map)["content"] == unit_map["dagger"]
		and registry_state.source_content_loader_unit_string_state("mace", unit_map, fallback_map)["content"] == unit_map["mace"]
		and registry_state.source_content_loader_unit_string_state("water", unit_map, fallback_map)["content"] == unit_map["water"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_unit_string_state("dagger", unit_map, fallback_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_unit_string_state("missing", unit_map, fallback_map)
	proof["unit_string_returns_one_key_envelope"] = (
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
	proof_state.write_proof("C08ContentLoaderUnitStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

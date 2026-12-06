extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.unitCommand(String) (N2597):
	# ContentLoader.unitCommand(String)
	# (ContentLoader.java:392-394):
	#     public UnitCommand unitCommand(String name){
	#         return getByName(ContentType.unitCommand, name);
	#     }
	# A pure delegate into getByName (N2554) with the
	# type fixed to ContentType.unitCommand (ordinal 16,
	# ctype/ContentType.java declares unitCommand=16,
	# the second-to-last declared constant). NO logic
	# is copied: the null-name guard, the null-map
	# guard, the block-only fallback and the map lookup
	# all live in source_content_loader_get_by_name_state.
	# The proof drives the delegate with synthetic
	# frames (no live game state) through every callee
	# branch, and pins that the type is fixed to
	# unitCommand -- move resolves to the first COMMAND
	# (move), never the first unit (dagger) or the
	# first block (stone-wall). TRAP (inherited name
	# semantics): name == null returns null before
	# anything else; a null per-type map returns null;
	# the legacy-name fallback applies ONLY when type
	# == ContentType.block -- here the type is always
	# unitCommand, so the fallback NEVER applies (unlike
	# block(String), where it always applies); a name
	# absent from the fallback keeps itself, and a name
	# absent from the per-type map returns null.
	# TRAP (no fallback): water stays water and
	# resolves through the unitCommand map, never
	# remapped to shallow-water. TRAP (Godot 4.6.2,
	# the N2492 lesson): float zero constants in one
	# script all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are strings).
	# Frame layout: name_map is the per-type
	# contentNameMap entry for unitCommand (a
	# Dictionary name -> content identifier);
	# fallback_map is the static modContentNameMap
	# (SaveFileReader.java:70), a Dictionary of
	# legacy -> current block names, passed in as a
	# precomputed input and never consulted for
	# unitCommand.
	var fallback_map: Dictionary = {"water": "shallow-water", "craters": "crater-stone"}
	var command_map: Dictionary = {"move": "move-command", "repair": "repair-command", "mine": "mine-command", "assist": "assist-command", "water": "water-command"}

	# Normal branch: a name in the command map
	# returns the command itself (passthrough). The
	# type is fixed to unitCommand -- move is the
	# first COMMAND, not the first unit or block.
	proof["unit_command_string_normal_branch"] = (
		registry_state.source_content_loader_unit_command_string_state("move", command_map, fallback_map)["content"] == "move-command"
		and registry_state.source_content_loader_unit_command_string_state("repair", command_map, fallback_map)["content"] == "repair-command"
		and registry_state.source_content_loader_unit_command_string_state("mine", command_map, fallback_map)["content"] == "mine-command"
	)

	# A null name returns null before anything else
	# -- even before touching the map.
	proof["unit_command_string_null_name_is_null"] = (
		registry_state.source_content_loader_unit_command_string_state(null, command_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_unit_command_string_state(null, null, fallback_map)["content"] == null
	)

	# A null per-type map returns null, in its own
	# branch after the name check.
	proof["unit_command_string_null_map_is_null"] = (
		registry_state.source_content_loader_unit_command_string_state("move", null, fallback_map)["content"] == null
		and registry_state.source_content_loader_unit_command_string_state("repair", null, fallback_map)["content"] == null
	)

	# For ContentType.unitCommand the fallback is
	# never consulted: water stays water (found in
	# the command map as-is), and craters is not
	# remapped either (absent from the command map).
	# Had the fallback applied, water would have
	# become shallow-water and missed the map.
	proof["unit_command_string_no_block_fallback"] = (
		registry_state.source_content_loader_unit_command_string_state("water", command_map, fallback_map)["content"] == "water-command"
		and registry_state.source_content_loader_unit_command_string_state("craters", command_map, fallback_map)["content"] == null
	)

	# A name absent from the fallback table keeps
	# itself (get(name, name)) and is looked up
	# unchanged -- move is found directly, while
	# an unknown name stays unknown and the map
	# lookup returns null.
	proof["unit_command_string_fallback_missing_keeps_name"] = (
		registry_state.source_content_loader_unit_command_string_state("move", command_map, fallback_map)["content"] == "move-command"
		and registry_state.source_content_loader_unit_command_string_state("unknown-thing", command_map, fallback_map)["content"] == null
	)

	# A name absent from the per-type map returns
	# null (ObjectMap.get default) -- including the
	# empty name, which is a valid String but no
	# command is registered under it.
	proof["unit_command_string_missing_name_is_null"] = (
		registry_state.source_content_loader_unit_command_string_state("missing", command_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_unit_command_string_state("", command_map, fallback_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["unit_command_string_returns_content_passthrough"] = (
		registry_state.source_content_loader_unit_command_string_state("move", command_map, fallback_map)["content"] == command_map["move"]
		and registry_state.source_content_loader_unit_command_string_state("repair", command_map, fallback_map)["content"] == command_map["repair"]
		and registry_state.source_content_loader_unit_command_string_state("water", command_map, fallback_map)["content"] == command_map["water"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_unit_command_string_state("move", command_map, fallback_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_unit_command_string_state("missing", command_map, fallback_map)
	proof["unit_command_string_returns_one_key_envelope"] = (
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
	proof_state.write_proof("C08ContentLoaderUnitCommandStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

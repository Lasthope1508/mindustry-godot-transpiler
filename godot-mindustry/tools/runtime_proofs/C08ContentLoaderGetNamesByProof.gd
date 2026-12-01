extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.getNamesBy(ContentType) (N2560):
	# ContentLoader.getNamesBy(ContentType) (ContentLoader.java:265-267):
	#     public <T extends Content> ObjectMap<String, T> getNamesBy(ContentType type){
	#         return (ObjectMap<String, T>)contentNameMap[type.ordinal()];
	#     }
	# A pure passthrough on the frame: content_name_map
	# is the full contentNameMap (ContentLoader.java:28,
	# ObjectMap<String, MappableContent>[] indexed by
	# ContentType.ordinal()), each entry a Dictionary
	# name -> content identifier (strings) for that
	# type, or null when the per-type map is absent.
	# ContentType ordinals follow the declaration
	# order in ctype/ContentType.java (item=0,
	# block=1, mech_UNUSED=2, bullet=3, liquid=4,
	# status=5, unit=6, weather=7, effect_UNUSED=8,
	# sector=9, loadout_UNUSED=10, typeid_UNUSED=11,
	# error=12, planet=13, ammo_UNUSED=14, team=15,
	# unitCommand=16, unitStance=17). The proof drives
	# the function with a synthetic frame (no live
	# game state) and pins every trap.
	# TRAP (no bounds-check): an ordinal outside the
	# array is a Java ArrayIndexOutOfBounds, NOT null
	# -- the GD function keeps no guard; the proof
	# drives only valid ordinals. TRAP (alias): Java
	# returns the ObjectMap itself, not a copy -- the
	# returned Dictionary IS the frame entry, so
	# mutating it mutates the frame. TRAP (null slot):
	# the ctor allocates the array but a slot stays
	# null until that type is loaded -- getNamesBy
	# returns the null through (unlike getByName,
	# which guards it in N2554). TRAP (Godot 4.6.2
	# Dictionary equality is type-strict per value):
	# this proof compares entries field-by-field
	# instead of whole-Dictionary `==`. TRAP (Godot
	# 4.6.2, the N2492 lesson): float zero constants
	# in one script all take the sign of the first
	# zero constant in the file -- this proof uses no
	# float literal at all (all numbers are ints or
	# strings).
	var content_name_map: Array = [
		{"copper": "copper", "lead": "lead", "scrap": "scrap"}, # 0 item
		{"stone-wall": "stone-wall", "copper-wall": "copper-wall"}, # 1 block
		null, # 2 mech_UNUSED
		{"standard-bullet": "standard-bullet", "artillery-shell": "artillery-shell"}, # 3 bullet
		{"water": "water", "slag": "slag"}, # 4 liquid
		{"burning": "burning", "wet": "wet"}, # 5 status
		{"dagger": "dagger", "nova": "nova"}, # 6 unit
		{"clear": "clear", "rain": "rain"}, # 7 weather
		null, # 8 effect_UNUSED
		{"crater": "crater", "ruin": "ruin"}, # 9 sector
		null, # 10 loadout_UNUSED
		null, # 11 typeid_UNUSED
		null, # 12 error
		{"serpulo": "serpulo", "erekir": "erekir"}, # 13 planet
		null, # 14 ammo_UNUSED
		{"sharded": "sharded"}, # 15 team
		{"attack": "attack", "retreat": "retreat"}, # 16 unitCommand
		{"idle": "idle", "defend": "defend"}, # 17 unitStance
	]

	# Ordinal 0 (item) returns the item name map.
	var item_names = registry_state.source_content_loader_get_names_by_state(0, content_name_map)["names"]
	proof["get_names_by_returns_items"] = (
		item_names is Dictionary
		and item_names.size() == 3
		and item_names.get("copper") == "copper"
		and item_names.get("lead") == "lead"
		and item_names.get("scrap") == "scrap"
	)

	# Ordinal 1 (block) returns the block name map.
	var block_names = registry_state.source_content_loader_get_names_by_state(1, content_name_map)["names"]
	proof["get_names_by_returns_blocks"] = (
		block_names is Dictionary
		and block_names.size() == 2
		and block_names.get("stone-wall") == "stone-wall"
		and block_names.get("copper-wall") == "copper-wall"
	)

	# Ordinal 4 (liquid) returns the liquid name map.
	var liquid_names = registry_state.source_content_loader_get_names_by_state(4, content_name_map)["names"]
	proof["get_names_by_returns_liquid"] = (
		liquid_names is Dictionary
		and liquid_names.size() == 2
		and liquid_names.get("water") == "water"
		and liquid_names.get("slag") == "slag"
	)

	# Ordinal 6 (unit) returns the unit name map.
	var unit_names = registry_state.source_content_loader_get_names_by_state(6, content_name_map)["names"]
	proof["get_names_by_returns_units"] = (
		unit_names is Dictionary
		and unit_names.size() == 2
		and unit_names.get("dagger") == "dagger"
		and unit_names.get("nova") == "nova"
	)

	# An unused type still has a null slot -- the
	# null passes through, it is not an empty map
	# (ordinals 2, 8, 10 and 12).
	proof["get_names_by_returns_null_map"] = (
		registry_state.source_content_loader_get_names_by_state(2, content_name_map)["names"] == null
		and registry_state.source_content_loader_get_names_by_state(8, content_name_map)["names"] == null
		and registry_state.source_content_loader_get_names_by_state(10, content_name_map)["names"] == null
		and registry_state.source_content_loader_get_names_by_state(12, content_name_map)["names"] == null
	)

	# Alias: the returned Dictionary IS the frame
	# entry -- adding a key to it grows the frame
	# entry itself. A fresh frame is used here so
	# the mutation does not leak into the other
	# keys' frames.
	var alias_map: Array = [{"copper": "copper"}, {"stone-wall": "stone-wall"}]
	var alias_got = registry_state.source_content_loader_get_names_by_state(0, alias_map)["names"]
	alias_got["titanium"] = "titanium"
	proof["get_names_by_returns_same_dictionary"] = (
		alias_map[0].size() == 2
		and alias_map[0].get("titanium") == "titanium"
	)

	# Entries are preserved as name -> content
	# pairs across types (id order of the map is
	# not sorted or reordered by the function).
	proof["get_names_by_preserves_entries"] = (
		registry_state.source_content_loader_get_names_by_state(0, content_name_map)["names"].get("lead") == "lead"
		and registry_state.source_content_loader_get_names_by_state(13, content_name_map)["names"].get("erekir") == "erekir"
		and registry_state.source_content_loader_get_names_by_state(13, content_name_map)["names"].get("serpulo") == "serpulo"
		and registry_state.source_content_loader_get_names_by_state(16, content_name_map)["names"].get("retreat") == "retreat"
		and registry_state.source_content_loader_get_names_by_state(17, content_name_map)["names"].get("defend") == "defend"
		and registry_state.source_content_loader_get_names_by_state(15, content_name_map)["names"].get("sharded") == "sharded"
	)

	# The result is the one-key envelope
	# {"names": Dictionary} -- and the null-slot
	# case keeps the same single key with a null
	# value.
	var envelope: Dictionary = registry_state.source_content_loader_get_names_by_state(0, content_name_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_get_names_by_state(2, content_name_map)
	proof["get_names_by_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("names")
		and envelope["names"] is Dictionary
		and null_envelope.size() == 1
		and null_envelope.has("names")
		and null_envelope["names"] == null
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderGetNamesByProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

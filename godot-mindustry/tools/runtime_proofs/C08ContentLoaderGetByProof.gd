extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.getBy(ContentType) (N2558):
	# ContentLoader.getBy(ContentType) (ContentLoader.java:261-263):
	#     public <T extends Content> Seq<T> getBy(ContentType type){
	#         return (Seq<T>)contentMap[type.ordinal()];
	#     }
	# A pure passthrough on the frame: content_map is
	# the full contentMap (ContentLoader.java:29,
	# Seq<Content>[] indexed by ContentType.ordinal()),
	# each entry an Array of content identifiers
	# (strings) for that type in id order.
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
	# returns the Seq itself, not a copy -- the
	# returned Array IS the frame entry, so mutating
	# it mutates the frame. TRAP (empty Seq): an
	# unused type still has a live (empty) entry --
	# the frame never holds null for an ordinal.
	# TRAP (Godot 4.6.2, the N2492 lesson): float
	# zero constants in one script all take the sign
	# of the first zero constant in the file -- this
	# proof uses no float literal at all (all numbers
	# are ints or strings).
	var content_map: Array = [
		["copper", "lead", "scrap"], # 0 item
		["stone-wall", "copper-wall"], # 1 block
		[], # 2 mech_UNUSED
		["standard-bullet", "artillery-shell"], # 3 bullet
		["water", "slag"], # 4 liquid
		["burning", "wet"], # 5 status
		["dagger", "nova"], # 6 unit
		["clear", "rain"], # 7 weather
		[], # 8 effect_UNUSED
		["crater", "ruin"], # 9 sector
		[], # 10 loadout_UNUSED
		[], # 11 typeid_UNUSED
		[], # 12 error
		["serpulo", "erekir"], # 13 planet
		[], # 14 ammo_UNUSED
		["sharded"], # 15 team
		["attack", "retreat"], # 16 unitCommand
		["idle", "defend"], # 17 unitStance
	]

	# Ordinal 0 (item) returns the item Seq.
	proof["get_by_returns_items"] = (
		registry_state.source_content_loader_get_by_state(0, content_map)["contents"] == ["copper", "lead", "scrap"]
	)

	# Ordinal 1 (block) returns the block Seq.
	proof["get_by_returns_blocks"] = (
		registry_state.source_content_loader_get_by_state(1, content_map)["contents"] == ["stone-wall", "copper-wall"]
	)

	# Ordinal 4 (liquid) returns the liquid Seq.
	proof["get_by_returns_liquid"] = (
		registry_state.source_content_loader_get_by_state(4, content_map)["contents"] == ["water", "slag"]
	)

	# Ordinal 6 (unit) returns the unit Seq.
	proof["get_by_returns_units"] = (
		registry_state.source_content_loader_get_by_state(6, content_map)["contents"] == ["dagger", "nova"]
	)

	# An unused type still has a live (empty) Seq,
	# never null (ordinals 2 and 8).
	proof["get_by_returns_empty_seq"] = (
		registry_state.source_content_loader_get_by_state(2, content_map)["contents"] == []
		and registry_state.source_content_loader_get_by_state(2, content_map)["contents"].size() == 0
		and registry_state.source_content_loader_get_by_state(8, content_map)["contents"] == []
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [["copper", "lead"], ["stone-wall"]]
	var alias_got: Array = registry_state.source_content_loader_get_by_state(0, alias_map)["contents"]
	alias_got.append("titanium")
	proof["get_by_returns_same_array"] = (
		alias_map[0].size() == 3
		and alias_map[0][2] == "titanium"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["get_by_preserves_element_order"] = (
		registry_state.source_content_loader_get_by_state(0, content_map)["contents"][0] == "copper"
		and registry_state.source_content_loader_get_by_state(0, content_map)["contents"][1] == "lead"
		and registry_state.source_content_loader_get_by_state(0, content_map)["contents"][2] == "scrap"
		and registry_state.source_content_loader_get_by_state(13, content_map)["contents"][0] == "serpulo"
		and registry_state.source_content_loader_get_by_state(13, content_map)["contents"][1] == "erekir"
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_get_by_state(0, content_map)
	proof["get_by_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderGetByProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

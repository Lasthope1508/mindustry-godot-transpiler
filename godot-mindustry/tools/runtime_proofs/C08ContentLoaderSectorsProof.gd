extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.sectors() (N2572):
	# ContentLoader.sectors() (ContentLoader.java:336-338):
	#     public Seq<SectorPreset> sectors(){
	#         return getBy(ContentType.sector);
	#     }
	# A pure delegate into source_content_loader_get_by_state
	# (N2558) with the type ordinal fixed to 9 (sector).
	# The proof drives the function with a synthetic frame
	# (no live game state) and pins every trap. The frame
	# below is synthetic: only ordinals 0 (items, unused
	# here), 6 (units, for the fixed-ordinal contrast) and
	# 9 (sectors) are populated, so the pins are about
	# order and identity within the frame, not about
	# upstream sector ids. The sector names are real
	# (SectorPresets.java: groundZero, saltFlats,
	# frozenForest -- declared in load order).
	# TRAP (fixed ordinal): the delegate fixes the ordinal
	# to 9 -- sectors() always returns the sector Seq,
	# never another type's Seq. TRAP (id order): the Seq
	# is indexed by content id, so the first element is
	# the id-0 sector preset and the order is the Seq
	# order. TRAP (alias): Java returns the Seq itself,
	# not a copy -- the returned Array IS the frame entry,
	# so mutating it mutates the frame. TRAP (Seq, not a
	# SectorPreset): sectors() returns the whole
	# Seq<SectorPreset>, unlike sector(String) (N2570)
	# which returns one SectorPreset by name.
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the
	# first zero constant in the file -- this proof uses
	# no float literal at all (all numbers are ints or
	# strings).
	var content_map: Array = [
		["copper", "lead"], # 0 item
		["stone-wall"], # 1 block
		[], # 2 mech_UNUSED
		[], # 3 bullet
		["water"], # 4 liquid
		["burning"], # 5 status
		["dagger"], # 6 unit
		[], # 7 weather
		[], # 8 effect_UNUSED
		["groundZero", "saltFlats", "frozenForest"], # 9 sector
	]

	# Ordinal 9 (sector) returns the sector Seq.
	proof["sectors_returns_sectors"] = (
		registry_state.source_content_loader_sectors_state(content_map)["contents"] == ["groundZero", "saltFlats", "frozenForest"]
	)

	# The delegate fixes the ordinal to 9: the result
	# equals getBy(9, map) and differs from getBy(6, map).
	proof["sectors_uses_fixed_sector_ordinal"] = (
		registry_state.source_content_loader_sectors_state(content_map)["contents"] == registry_state.source_content_loader_get_by_state(9, content_map)["contents"]
		and registry_state.source_content_loader_sectors_state(content_map)["contents"] != registry_state.source_content_loader_get_by_state(6, content_map)["contents"]
	)

	# Element order is id order: the first element is
	# the id-0 sector preset.
	proof["sectors_returns_first_sector_by_id"] = (
		registry_state.source_content_loader_sectors_state(content_map)["contents"][0] == "groundZero"
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [[], [], [], [], [], [], [], [], [], ["groundZero"]]
	var alias_got: Array = registry_state.source_content_loader_sectors_state(alias_map)["contents"]
	alias_got.append("saltFlats")
	proof["sectors_returns_same_array"] = (
		alias_map[9].size() == 2
		and alias_map[9][1] == "saltFlats"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["sectors_preserves_element_order"] = (
		registry_state.source_content_loader_sectors_state(content_map)["contents"][0] == "groundZero"
		and registry_state.source_content_loader_sectors_state(content_map)["contents"][1] == "saltFlats"
		and registry_state.source_content_loader_sectors_state(content_map)["contents"][2] == "frozenForest"
	)

	# The result is the whole Seq<SectorPreset>, not a
	# single SectorPreset.
	proof["sectors_returns_seq_not_single_sector"] = (
		registry_state.source_content_loader_sectors_state(content_map)["contents"] is Array
		and registry_state.source_content_loader_sectors_state(content_map)["contents"].size() == 3
	)

	# An empty sector Seq is a live (empty) Seq, never
	# null.
	var empty_map: Array = [[], [], [], [], [], [], [], [], [], []]
	proof["sectors_returns_empty_seq_when_no_sectors"] = (
		registry_state.source_content_loader_sectors_state(empty_map)["contents"] == []
		and registry_state.source_content_loader_sectors_state(empty_map)["contents"].size() == 0
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_sectors_state(content_map)
	proof["sectors_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderSectorsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

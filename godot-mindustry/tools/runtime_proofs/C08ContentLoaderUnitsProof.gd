extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.units() (N2575):
	# ContentLoader.units() (ContentLoader.java:344-346):
	#     public Seq<UnitType> units(){
	#         return getBy(ContentType.unit);
	#     }
	# A pure delegate into source_content_loader_get_by_state
	# (N2558) with the type ordinal fixed to 6 (unit).
	# The proof drives the function with a synthetic frame
	# (no live game state) and pins every trap. The frame
	# below is synthetic: only ordinals 0 (items, unused
	# here), 6 (units) and 9 (sectors, for the
	# fixed-ordinal contrast) are populated, so the pins
	# are about order and identity within the frame, not
	# about upstream unit ids. The unit names are real
	# (UnitTypes.java: dagger, mace, fortress -- declared
	# in load order, dagger first at line 99).
	# TRAP (fixed ordinal): the delegate fixes the ordinal
	# to 6 -- units() always returns the unit Seq, never
	# another type's Seq. TRAP (id order): the Seq is
	# indexed by content id, so the first element is the
	# id-0 unit type and the order is the Seq order.
	# TRAP (alias): Java returns the Seq itself, not a
	# copy -- the returned Array IS the frame entry, so
	# mutating it mutates the frame. TRAP (Seq, not a
	# UnitType): units() returns the whole Seq<UnitType>,
	# unlike unit(int) (N2563) which returns one UnitType
	# by id.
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
		["dagger", "mace", "fortress"], # 6 unit
		[], # 7 weather
		[], # 8 effect_UNUSED
		["groundZero"], # 9 sector
	]

	# Ordinal 6 (unit) returns the unit Seq.
	proof["units_returns_units"] = (
		registry_state.source_content_loader_units_state(content_map)["contents"] == ["dagger", "mace", "fortress"]
	)

	# The delegate fixes the ordinal to 6: the result
	# equals getBy(6, map) and differs from getBy(9, map).
	proof["units_uses_fixed_unit_ordinal"] = (
		registry_state.source_content_loader_units_state(content_map)["contents"] == registry_state.source_content_loader_get_by_state(6, content_map)["contents"]
		and registry_state.source_content_loader_units_state(content_map)["contents"] != registry_state.source_content_loader_get_by_state(9, content_map)["contents"]
	)

	# Element order is id order: the first element is
	# the id-0 unit type.
	proof["units_returns_first_unit_by_id"] = (
		registry_state.source_content_loader_units_state(content_map)["contents"][0] == "dagger"
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [[], [], [], [], [], [], ["dagger"], [], [], []]
	var alias_got: Array = registry_state.source_content_loader_units_state(alias_map)["contents"]
	alias_got.append("mace")
	proof["units_returns_same_array"] = (
		alias_map[6].size() == 2
		and alias_map[6][1] == "mace"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["units_preserves_element_order"] = (
		registry_state.source_content_loader_units_state(content_map)["contents"][0] == "dagger"
		and registry_state.source_content_loader_units_state(content_map)["contents"][1] == "mace"
		and registry_state.source_content_loader_units_state(content_map)["contents"][2] == "fortress"
	)

	# The result is the whole Seq<UnitType>, not a
	# single UnitType.
	proof["units_returns_seq_not_single_unit"] = (
		registry_state.source_content_loader_units_state(content_map)["contents"] is Array
		and registry_state.source_content_loader_units_state(content_map)["contents"].size() == 3
	)

	# An empty unit Seq is a live (empty) Seq, never
	# null.
	var empty_map: Array = [[], [], [], [], [], [], [], [], [], []]
	proof["units_returns_empty_seq_when_no_units"] = (
		registry_state.source_content_loader_units_state(empty_map)["contents"] == []
		and registry_state.source_content_loader_units_state(empty_map)["contents"].size() == 0
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_units_state(content_map)
	proof["units_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderUnitsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.unitStances() (N2596):
	# ContentLoader.unitStances() (ContentLoader.java:372-374):
	#     public Seq<UnitStance> unitStances(){
	#         return getBy(ContentType.unitStance);
	#     }
	# A pure delegate into source_content_loader_get_by_state
	# (N2558) with the type ordinal fixed to 17
	# (unitStance). The proof drives the function with a
	# synthetic frame (no live game state) and pins every
	# trap. The frame below is synthetic: only ordinals 0
	# (items, for the fixed-ordinal contrast), 1 (blocks)
	# and 17 (unit stances) are populated, so the pins are
	# about order and identity within the frame, not about
	# upstream stance ids. The stance names are real
	# (UnitStance.java:84-86: stop, holdfire,
	# pursuetarget, in id order).
	# TRAP (fixed ordinal): the delegate fixes the ordinal
	# to 17 -- unitStances() always returns the unit-stance
	# Seq, never another type's Seq. TRAP (id order): the
	# Seq is indexed by content id, so the first element
	# is the id-0 stance and the order is the Seq order.
	# TRAP (alias): Java returns the Seq itself, not a
	# copy -- the returned Array IS the frame entry, so
	# mutating it mutates the frame. TRAP (Seq, not a
	# UnitStance): unitStances() returns the whole
	# Seq<UnitStance>, unlike unitStance(int)
	# (ContentLoader.java:376-378) which returns one
	# UnitStance by id.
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
		["groundZero"], # 9 sector
		[], # 10 loadout_UNUSED
		[], # 11 typeid_UNUSED
		[], # 12 error
		["serpulo", "erekir"], # 13 planet
		[], # 14 ammo_UNUSED
		[], # 15 team
		[], # 16 unitCommand
		["stop", "holdfire", "pursuetarget"], # 17 unitStance
	]

	# Ordinal 17 (unitStance) returns the unit-stance Seq.
	proof["unit_stances_returns_unit_stances"] = (
		registry_state.source_content_loader_unit_stances_state(content_map)["contents"] == ["stop", "holdfire", "pursuetarget"]
	)

	# The delegate fixes the ordinal to 17: the result
	# equals getBy(17, map) and differs from getBy(0, map).
	proof["unit_stances_uses_fixed_unit_stance_ordinal"] = (
		registry_state.source_content_loader_unit_stances_state(content_map)["contents"] == registry_state.source_content_loader_get_by_state(17, content_map)["contents"]
		and registry_state.source_content_loader_unit_stances_state(content_map)["contents"] != registry_state.source_content_loader_get_by_state(0, content_map)["contents"]
	)

	# Element order is id order: the first element is
	# the id-0 stance.
	proof["unit_stances_returns_first_unit_stance_by_id"] = (
		registry_state.source_content_loader_unit_stances_state(content_map)["contents"][0] == "stop"
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], ["stop"]]
	var alias_got: Array = registry_state.source_content_loader_unit_stances_state(alias_map)["contents"]
	alias_got.append("holdfire")
	proof["unit_stances_returns_same_array"] = (
		alias_map[17].size() == 2
		and alias_map[17][1] == "holdfire"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["unit_stances_preserves_element_order"] = (
		registry_state.source_content_loader_unit_stances_state(content_map)["contents"][0] == "stop"
		and registry_state.source_content_loader_unit_stances_state(content_map)["contents"][1] == "holdfire"
		and registry_state.source_content_loader_unit_stances_state(content_map)["contents"][2] == "pursuetarget"
	)

	# The result is the whole Seq<UnitStance>, not a
	# single UnitStance.
	proof["unit_stances_returns_seq_not_single_unit_stance"] = (
		registry_state.source_content_loader_unit_stances_state(content_map)["contents"] is Array
		and registry_state.source_content_loader_unit_stances_state(content_map)["contents"].size() == 3
	)

	# An empty unit-stance Seq is a live (empty) Seq,
	# never null.
	var empty_map: Array = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []]
	proof["unit_stances_returns_empty_seq_when_no_unit_stances"] = (
		registry_state.source_content_loader_unit_stances_state(empty_map)["contents"] == []
		and registry_state.source_content_loader_unit_stances_state(empty_map)["contents"].size() == 0
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_unit_stances_state(content_map)
	proof["unit_stances_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderUnitStancesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

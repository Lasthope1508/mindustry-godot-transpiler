extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.unitCommands() (N2596):
	# ContentLoader.unitCommands() (ContentLoader.java:384-386):
	#     public Seq<UnitCommand> unitCommands(){
	#         return getBy(ContentType.unitCommand);
	#     }
	# A pure delegate into source_content_loader_get_by_state
	# (N2558) with the type ordinal fixed to 16
	# (unitCommand). The proof drives the function with a
	# synthetic frame (no live game state) and pins every
	# trap. The frame below is synthetic: only ordinals 0
	# (items, for the fixed-ordinal contrast), 1 (blocks)
	# and 16 (unit commands) are populated, so the pins
	# are about order and identity within the frame, not
	# about upstream command ids. The command names are
	# real (UnitCommand.java:76/80/81: move, repair,
	# rebuild, in id order).
	# TRAP (fixed ordinal): the delegate fixes the ordinal
	# to 16 -- unitCommands() always returns the
	# unit-command Seq, never another type's Seq. TRAP (id
	# order): the Seq is indexed by content id, so the
	# first element is the id-0 command and the order is
	# the Seq order. TRAP (alias): Java returns the Seq
	# itself, not a copy -- the returned Array IS the
	# frame entry, so mutating it mutates the frame. TRAP
	# (Seq, not a UnitCommand): unitCommands() returns
	# the whole Seq<UnitCommand>, unlike unitCommand(int)
	# (ContentLoader.java:388-390) which returns one
	# UnitCommand by id.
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
		["move", "repair", "rebuild"], # 16 unitCommand
	]

	# Ordinal 16 (unitCommand) returns the unit-command Seq.
	proof["unit_commands_returns_unit_commands"] = (
		registry_state.source_content_loader_unit_commands_state(content_map)["contents"] == ["move", "repair", "rebuild"]
	)

	# The delegate fixes the ordinal to 16: the result
	# equals getBy(16, map) and differs from getBy(0, map).
	proof["unit_commands_uses_fixed_unit_command_ordinal"] = (
		registry_state.source_content_loader_unit_commands_state(content_map)["contents"] == registry_state.source_content_loader_get_by_state(16, content_map)["contents"]
		and registry_state.source_content_loader_unit_commands_state(content_map)["contents"] != registry_state.source_content_loader_get_by_state(0, content_map)["contents"]
	)

	# Element order is id order: the first element is
	# the id-0 command.
	proof["unit_commands_returns_first_unit_command_by_id"] = (
		registry_state.source_content_loader_unit_commands_state(content_map)["contents"][0] == "move"
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], ["move"]]
	var alias_got: Array = registry_state.source_content_loader_unit_commands_state(alias_map)["contents"]
	alias_got.append("repair")
	proof["unit_commands_returns_same_array"] = (
		alias_map[16].size() == 2
		and alias_map[16][1] == "repair"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["unit_commands_preserves_element_order"] = (
		registry_state.source_content_loader_unit_commands_state(content_map)["contents"][0] == "move"
		and registry_state.source_content_loader_unit_commands_state(content_map)["contents"][1] == "repair"
		and registry_state.source_content_loader_unit_commands_state(content_map)["contents"][2] == "rebuild"
	)

	# The result is the whole Seq<UnitCommand>, not a
	# single UnitCommand.
	proof["unit_commands_returns_seq_not_single_unit_command"] = (
		registry_state.source_content_loader_unit_commands_state(content_map)["contents"] is Array
		and registry_state.source_content_loader_unit_commands_state(content_map)["contents"].size() == 3
	)

	# An empty unit-command Seq is a live (empty) Seq,
	# never null.
	var empty_map: Array = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []]
	proof["unit_commands_returns_empty_seq_when_no_unit_commands"] = (
		registry_state.source_content_loader_unit_commands_state(empty_map)["contents"] == []
		and registry_state.source_content_loader_unit_commands_state(empty_map)["contents"].size() == 0
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_unit_commands_state(content_map)
	proof["unit_commands_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderUnitCommandsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

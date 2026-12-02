extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.unitStance(int) (N2568):
	# ContentLoader.unitStance(int) (ContentLoader.java:376-378):
	#     public UnitStance unitStance(int id){
	#         return getByID(ContentType.unitStance, id);
	#     }
	# A pure delegate into getByID (N2551) with the
	# type fixed to ContentType.unitStance (ordinal
	# 17, ctype/ContentType.java declares item=0,
	# block=1, mech_UNUSED=2, bullet=3, liquid=4,
	# status=5, unit=6, weather=7, effect_UNUSED=8,
	# sector=9, loadout_UNUSED=10, typeid_UNUSED=11,
	# error=12, planet=13, ammo_UNUSED=14, team=15,
	# unitCommand=16, unitStance=17). NO logic is
	# copied: the mapper activation triple-condition,
	# the fallback to contentMap[17][0] (default ID
	# 0) and the negative-id null all live in
	# source_content_loader_get_by_id_state. The
	# proof drives the delegate with synthetic
	# frames (no live game state) through every
	# callee branch, and pins that the type is
	# fixed to unitStance -- id 0 resolves to the
	# first UNIT STANCE ("stop"), never the first
	# item ("copper"), the first block
	# ("stone-wall"), the first liquid ("water")
	# or the first unit ("dagger"). The stance
	# names and their order are real: UnitStance
	# .loadAll() (UnitStance.java:84-95) creates
	# them in this order -- stop, holdfire,
	# pursuetarget, patrol, ram, boost,
	# holdposition, mineauto -- and content ids
	# follow creation order.
	# TRAP (inherited id semantics): normal branch
	# -- id < 0 or id >= size returns null; mapper
	# branch -- id < 0 returns null, an id past the
	# mapped length OR a null mapped element returns
	# contentMap[17][0], NOT null. TRAP (activation):
	# the mapper branch fires only when ALL THREE
	# hold -- mapper != null, mapper[17] != null,
	# length != 0 -- so a per-type mapper of [] or
	# a null per-type entry falls through to the
	# normal branch. TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script
	# all take the sign of the first zero constant
	# in the file -- this proof uses no float
	# literal at all (all numbers are ints or
	# strings).
	# Frame layout: content_map is indexed by
	# ContentType.ordinal() -- 0 items, 1 blocks,
	# 2 mech_UNUSED (empty), 3 bullets, 4 liquids,
	# 5 statuses, 6 units, 7-16 null (the callee
	# never reads them), 17 unit stances. The
	# mapper frames mirror it; entries for other
	# ordinals are null because the callee only
	# ever reads index 17.
	var content_map: Array = [["copper", "lead", "scrap"], ["stone-wall", "copper-wall", "conveyor"], [], ["bullet-a", "bullet-b"], ["water", "slag", "cryofluid", "oil"], ["burning", "freezing"], ["dagger", "mace", "fortress", "scepter"], null, null, null, null, null, null, null, null, null, null, ["stop", "holdfire", "pursuetarget", "patrol", "ram", "boost", "holdposition", "mineauto"]]
	var mapper_full: Array = [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, ["mapped-stop", "mapped-holdfire"]]
	var mapper_null_element: Array = [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, ["mapped-stop", null]]
	var mapper_empty_stance: Array = [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, []]
	var mapper_null_stance: Array = [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null]

	# Normal branch (no mapper): a valid id returns
	# the stance itself (passthrough); id >= size or
	# id < 0 returns null. The type is fixed to
	# unitStance -- id 0 is the first UNIT STANCE,
	# not the first item, block, liquid or unit.
	proof["unit_stance_int_normal_branch"] = (
		registry_state.source_content_loader_unit_stance_int_state(0, content_map, null)["content"] == "stop"
		and registry_state.source_content_loader_unit_stance_int_state(1, content_map, null)["content"] == "holdfire"
		and registry_state.source_content_loader_unit_stance_int_state(2, content_map, null)["content"] == "pursuetarget"
		and registry_state.source_content_loader_unit_stance_int_state(7, content_map, null)["content"] == "mineauto"
		and registry_state.source_content_loader_unit_stance_int_state(8, content_map, null)["content"] == null
		and registry_state.source_content_loader_unit_stance_int_state(-1, content_map, null)["content"] == null
	)

	# Mapper branch (live mapper): a mapped id
	# returns the mapped stance.
	proof["unit_stance_int_mapper_branch"] = (
		registry_state.source_content_loader_unit_stance_int_state(0, content_map, mapper_full)["content"] == "mapped-stop"
		and registry_state.source_content_loader_unit_stance_int_state(1, content_map, mapper_full)["content"] == "mapped-holdfire"
	)

	# Mapper-branch fallback to ID 0: an id past the
	# mapped length OR a null mapped element returns
	# contentMap[17][0] -- NOT null. (id 2 is past
	# the mapped length of 2; id 1 maps to null in
	# the null-element mapper.)
	proof["unit_stance_int_mapper_fallback_to_zero"] = (
		registry_state.source_content_loader_unit_stance_int_state(2, content_map, mapper_full)["content"] == "stop"
		and registry_state.source_content_loader_unit_stance_int_state(1, content_map, mapper_null_element)["content"] == "stop"
	)

	# Mapper-branch negative id: id < 0 returns null
	# even under a live mapper, before the fallback
	# is considered.
	proof["unit_stance_int_mapper_negative_is_null"] = (
		registry_state.source_content_loader_unit_stance_int_state(-1, content_map, mapper_full)["content"] == null
		and registry_state.source_content_loader_unit_stance_int_state(-5, content_map, mapper_full)["content"] == null
	)

	# Empty per-type mapper falls through: mapper[17]
	# is [] (length 0), so the triple condition fails
	# and the normal branch answers.
	proof["unit_stance_int_empty_mapper_falls_through"] = (
		registry_state.source_content_loader_unit_stance_int_state(1, content_map, mapper_empty_stance)["content"] == "holdfire"
		and registry_state.source_content_loader_unit_stance_int_state(9, content_map, mapper_empty_stance)["content"] == null
	)

	# Null per-type mapper entry falls through:
	# mapper[17] is null, so the triple condition
	# fails and the normal branch answers.
	proof["unit_stance_int_null_mapper_entry_falls_through"] = (
		registry_state.source_content_loader_unit_stance_int_state(0, content_map, mapper_null_stance)["content"] == "stop"
		and registry_state.source_content_loader_unit_stance_int_state(2, content_map, mapper_null_stance)["content"] == "pursuetarget"
	)

	# Null mapper uses the normal branch wholesale.
	proof["unit_stance_int_null_mapper_uses_normal_branch"] = (
		registry_state.source_content_loader_unit_stance_int_state(2, content_map, null)["content"] == "pursuetarget"
		and registry_state.source_content_loader_unit_stance_int_state(0, content_map, null)["content"] == "stop"
	)

	# The result is the one-key envelope
	# {"content": Variant}.
	var envelope: Dictionary = registry_state.source_content_loader_unit_stance_int_state(0, content_map, null)
	proof["unit_stance_int_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("content")
		and envelope["content"] is String
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderUnitStanceIntProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

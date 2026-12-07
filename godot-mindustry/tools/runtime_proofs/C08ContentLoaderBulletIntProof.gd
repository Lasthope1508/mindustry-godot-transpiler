extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.bullet(int) (N2607):
	# ContentLoader.bullet(int) (ContentLoader.java:324-326):
	#     public BulletType bullet(int id){
	#         return getByID(ContentType.bullet, id);
	#     }
	# A pure delegate into getByID (N2551) with the
	# type fixed to ContentType.bullet (ordinal 3,
	# ctype/ContentType.java declares item=0,
	# block=1, mech_UNUSED=2, bullet=3). NO logic
	# is copied: the mapper activation
	# triple-condition, the fallback to
	# contentMap[3][0] (default ID 0) and the
	# negative-id null all live in
	# source_content_loader_get_by_id_state. The
	# proof drives the delegate with synthetic
	# frames (no live game state) through every
	# callee branch, and pins that the type is
	# fixed to bullet -- id 0 resolves to the
	# first BULLET ("standard-bullet"), never the
	# first item ("copper").
	# TRAP (inherited id semantics): normal branch
	# -- id < 0 or id >= size returns null; mapper
	# branch -- id < 0 returns null, an id past the
	# mapped length OR a null mapped element returns
	# contentMap[3][0], NOT null. TRAP (activation):
	# the mapper branch fires only when ALL THREE
	# hold -- mapper != null, mapper[3] != null,
	# length != 0 -- so a per-type mapper of [] or
	# a null per-type entry falls through to the
	# normal branch. TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script
	# all take the sign of the first zero constant
	# in the file -- this proof uses no float
	# literal at all (all numbers are ints or
	# strings).
	var content_map: Array = [["copper", "lead"], ["stone-wall"], ["mech"], ["standard-bullet", "flak-bullet"]]
	var mapper_full: Array = [["mapped-copper"], ["mapped-wall"], ["mapped-mech"], ["mapped-bullet", "mapped-bullet-2"]]
	var mapper_null_element: Array = [["mapped-copper"], ["mapped-wall"], ["mapped-mech"], ["mapped-bullet", null]]
	var mapper_empty_bullet: Array = [["mapped-copper"], ["mapped-wall"], ["mapped-mech"], []]
	var mapper_null_bullet: Array = [["mapped-copper"], ["mapped-wall"], ["mapped-mech"], null]

	# Normal branch (no mapper): a valid id returns
	# the bullet itself (passthrough); id >= size or
	# id < 0 returns null. The type is fixed to
	# bullet -- id 0 is the first BULLET, not the
	# first item.
	proof["bullet_int_normal_branch"] = (
		registry_state.source_content_loader_bullet_int_state(0, content_map, null)["content"] == "standard-bullet"
		and registry_state.source_content_loader_bullet_int_state(1, content_map, null)["content"] == "flak-bullet"
	)

	# Out of range (normal branch): id >= size or
	# id < 0 returns null.
	proof["bullet_int_out_of_range_is_null"] = (
		registry_state.source_content_loader_bullet_int_state(2, content_map, null)["content"] == null
		and registry_state.source_content_loader_bullet_int_state(5, content_map, null)["content"] == null
		and registry_state.source_content_loader_bullet_int_state(-1, content_map, null)["content"] == null
	)

	# Mapper branch (live mapper): a mapped id
	# returns the mapped bullet.
	proof["bullet_int_mapper_branch"] = (
		registry_state.source_content_loader_bullet_int_state(0, content_map, mapper_full)["content"] == "mapped-bullet"
		and registry_state.source_content_loader_bullet_int_state(1, content_map, mapper_full)["content"] == "mapped-bullet-2"
	)

	# Mapper-branch fallback to ID 0: an id past the
	# mapped length OR a null mapped element returns
	# contentMap[3][0] -- NOT null. (id 2 is past
	# the mapped length of 2; id 1 maps to null in
	# the null-element mapper.)
	proof["bullet_int_mapper_fallback_to_zero"] = (
		registry_state.source_content_loader_bullet_int_state(2, content_map, mapper_full)["content"] == "standard-bullet"
		and registry_state.source_content_loader_bullet_int_state(1, content_map, mapper_null_element)["content"] == "standard-bullet"
	)

	# Mapper-branch negative id: id < 0 returns null
	# even under a live mapper, before the fallback
	# is considered.
	proof["bullet_int_mapper_negative_is_null"] = (
		registry_state.source_content_loader_bullet_int_state(-1, content_map, mapper_full)["content"] == null
		and registry_state.source_content_loader_bullet_int_state(-5, content_map, mapper_full)["content"] == null
	)

	# Empty per-type mapper falls through: mapper[3]
	# is [] (length 0), so the triple condition fails
	# and the normal branch answers.
	proof["bullet_int_empty_mapper_falls_through"] = (
		registry_state.source_content_loader_bullet_int_state(0, content_map, mapper_empty_bullet)["content"] == "standard-bullet"
		and registry_state.source_content_loader_bullet_int_state(2, content_map, mapper_empty_bullet)["content"] == null
	)

	# Null per-type mapper entry falls through:
	# mapper[3] is null, so the triple condition
	# fails and the normal branch answers.
	proof["bullet_int_null_mapper_entry_falls_through"] = (
		registry_state.source_content_loader_bullet_int_state(0, content_map, mapper_null_bullet)["content"] == "standard-bullet"
		and registry_state.source_content_loader_bullet_int_state(1, content_map, mapper_null_bullet)["content"] == "flak-bullet"
	)

	# The result is the one-key envelope
	# {"content": Variant}.
	var envelope: Dictionary = registry_state.source_content_loader_bullet_int_state(0, content_map, null)
	proof["bullet_int_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("content")
		and envelope["content"] is String
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderBulletIntProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

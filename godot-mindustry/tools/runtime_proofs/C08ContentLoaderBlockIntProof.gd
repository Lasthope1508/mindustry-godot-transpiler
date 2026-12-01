extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.block(int) (N2559):
	# ContentLoader.block(int) (ContentLoader.java:288-290):
	#     public Block block(int id){
	#         return getByID(ContentType.block, id);
	#     }
	# A pure delegate into getByID (N2551) with the
	# type fixed to ContentType.block (ordinal 1,
	# ctype/ContentType.java declares item=0,
	# block=1). NO logic is copied: the mapper
	# activation triple-condition, the fallback to
	# contentMap[1][0] (default ID 0) and the
	# negative-id null all live in
	# source_content_loader_get_by_id_state. The
	# proof drives the delegate with synthetic
	# frames (no live game state) through every
	# callee branch, and pins that the type is
	# fixed to block -- id 0 resolves to the first
	# BLOCK ("stone-wall"), never the first item
	# ("copper").
	# TRAP (inherited id semantics): normal branch
	# -- id < 0 or id >= size returns null; mapper
	# branch -- id < 0 returns null, an id past the
	# mapped length OR a null mapped element returns
	# contentMap[1][0], NOT null. TRAP (activation):
	# the mapper branch fires only when ALL THREE
	# hold -- mapper != null, mapper[1] != null,
	# length != 0 -- so a per-type mapper of [] or
	# a null per-type entry falls through to the
	# normal branch. TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script
	# all take the sign of the first zero constant
	# in the file -- this proof uses no float
	# literal at all (all numbers are ints or
	# strings).
	var content_map: Array = [["copper", "lead", "scrap"], ["stone-wall", "copper-wall", "conveyor"]]
	var mapper_full: Array = [["mapped-copper", null, "mapped-scrap"], ["mapped-wall", "mapped-wall-2"]]
	var mapper_null_element: Array = [["mapped-copper", null], ["mapped-wall", null]]
	var mapper_empty_block: Array = [["mapped-copper"], []]
	var mapper_null_block: Array = [["mapped-copper"], null]

	# Normal branch (no mapper): a valid id returns
	# the block itself (passthrough); id >= size or
	# id < 0 returns null. The type is fixed to
	# block -- id 0 is the first BLOCK, not the
	# first item.
	proof["block_int_normal_branch"] = (
		registry_state.source_content_loader_block_int_state(0, content_map, null)["content"] == "stone-wall"
		and registry_state.source_content_loader_block_int_state(1, content_map, null)["content"] == "copper-wall"
		and registry_state.source_content_loader_block_int_state(2, content_map, null)["content"] == "conveyor"
		and registry_state.source_content_loader_block_int_state(3, content_map, null)["content"] == null
		and registry_state.source_content_loader_block_int_state(-1, content_map, null)["content"] == null
	)

	# Mapper branch (live mapper): a mapped id
	# returns the mapped block.
	proof["block_int_mapper_branch"] = (
		registry_state.source_content_loader_block_int_state(0, content_map, mapper_full)["content"] == "mapped-wall"
		and registry_state.source_content_loader_block_int_state(1, content_map, mapper_full)["content"] == "mapped-wall-2"
	)

	# Mapper-branch fallback to ID 0: an id past the
	# mapped length OR a null mapped element returns
	# content_map[1][0] -- NOT null. (id 2 is past
	# the mapped length of 2; id 1 maps to null in
	# the null-element mapper.)
	proof["block_int_mapper_fallback_to_zero"] = (
		registry_state.source_content_loader_block_int_state(2, content_map, mapper_full)["content"] == "stone-wall"
		and registry_state.source_content_loader_block_int_state(1, content_map, mapper_null_element)["content"] == "stone-wall"
	)

	# Mapper-branch negative id: id < 0 returns null
	# even under a live mapper, before the fallback
	# is considered.
	proof["block_int_mapper_negative_is_null"] = (
		registry_state.source_content_loader_block_int_state(-1, content_map, mapper_full)["content"] == null
		and registry_state.source_content_loader_block_int_state(-5, content_map, mapper_full)["content"] == null
	)

	# Empty per-type mapper falls through: mapper[1]
	# is [] (length 0), so the triple condition fails
	# and the normal branch answers.
	proof["block_int_empty_mapper_falls_through"] = (
		registry_state.source_content_loader_block_int_state(1, content_map, mapper_empty_block)["content"] == "copper-wall"
		and registry_state.source_content_loader_block_int_state(5, content_map, mapper_empty_block)["content"] == null
	)

	# Null per-type mapper entry falls through:
	# mapper[1] is null, so the triple condition
	# fails and the normal branch answers.
	proof["block_int_null_mapper_entry_falls_through"] = (
		registry_state.source_content_loader_block_int_state(0, content_map, mapper_null_block)["content"] == "stone-wall"
		and registry_state.source_content_loader_block_int_state(2, content_map, mapper_null_block)["content"] == "conveyor"
	)

	# Null mapper uses the normal branch wholesale.
	proof["block_int_null_mapper_uses_normal_branch"] = (
		registry_state.source_content_loader_block_int_state(2, content_map, null)["content"] == "conveyor"
		and registry_state.source_content_loader_block_int_state(0, content_map, null)["content"] == "stone-wall"
	)

	# The result is the one-key envelope
	# {"content": Variant}.
	var envelope: Dictionary = registry_state.source_content_loader_block_int_state(0, content_map, null)
	proof["block_int_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("content")
		and envelope["content"] is String
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderBlockIntProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.getByID(ContentType, int) (N2551):
	# ContentLoader.getByID(ContentType, int) (ContentLoader.java:242-259):
	#     public <T extends Content> T getByID(ContentType type, int id){
	#         if(temporaryMapper != null && temporaryMapper[type.ordinal()] != null && temporaryMapper[type.ordinal()].length != 0){
	#             //-1 = invalid content
	#             if(id < 0){
	#                 return null;
	#             }
	#             if(temporaryMapper[type.ordinal()].length <= id || temporaryMapper[type.ordinal()][id] == null){
	#                 return (T)contentMap[type.ordinal()].get(0); //default value is always ID 0
	#             }
	#             return (T)temporaryMapper[type.ordinal()][id];
	#         }
	#         if(id >= contentMap[type.ordinal()].size || id < 0){
	#             return null;
	#         }
	#         return (T)contentMap[type.ordinal()].get(id);
	#     }
	# A pure lookup on the frame: content_map is the
	# full contentMap (ContentLoader.java:29,
	# Seq<Content>[] indexed by ContentType.ordinal()),
	# each entry an Array of content identifiers
	# (strings) for that type in id order;
	# temporary_mapper is null or an Array indexed by
	# ordinal whose entries are null or an Array of
	# content identifiers (which may contain nulls).
	# ContentType ordinals follow the declaration
	# order in ctype/ContentType.java (item=0,
	# block=1, ...). The proof drives the function
	# with synthetic frames (no live game state) and
	# pins every branch.
	# TRAP (activation): the mapper branch fires only
	# when ALL THREE hold -- mapper != null,
	# mapper[type] != null, length != 0 -- so a
	# per-type mapper of [] or a null per-type entry
	# falls through to the normal branch. TRAP
	# (fallback): inside the mapper branch an id past
	# the length OR a null element returns
	# content_map[type][0] (default ID 0), NOT null
	# -- unlike the normal branch, where id >= size
	# or id < 0 returns null. TRAP (negative id): id
	# < 0 returns null even inside the mapper branch,
	# before the fallback is considered. TRAP (Godot
	# 4.6.2, the N2492 lesson): float zero constants
	# in one script all take the sign of the first
	# zero constant in the file -- this proof uses no
	# float literal at all (all numbers are ints or
	# strings).
	var content_map: Array = [["copper", "lead", "scrap"], ["stone-wall", "copper-wall"]]
	var mapper_full: Array = [["mapped-copper", null, "mapped-scrap"], ["mapped-wall", "mapped-wall-2"]]
	var mapper_empty_entry: Array = [[], ["mapped-wall"]]
	var mapper_null_entry: Array = [null, ["mapped-wall"]]

	# Normal branch (no mapper): a valid id returns
	# the element itself (passthrough); id >= size
	# or id < 0 returns null. (item=0, block=1.)
	proof["get_by_id_normal_branch"] = (
		registry_state.source_content_loader_get_by_id_state(0, 1, content_map, null)["content"] == "lead"
		and registry_state.source_content_loader_get_by_id_state(0, 0, content_map, null)["content"] == "copper"
		and registry_state.source_content_loader_get_by_id_state(1, 1, content_map, null)["content"] == "copper-wall"
		and registry_state.source_content_loader_get_by_id_state(0, 3, content_map, null)["content"] == null
		and registry_state.source_content_loader_get_by_id_state(0, -1, content_map, null)["content"] == null
	)

	# Mapper branch (live mapper): a mapped id
	# returns the mapped element, per type.
	proof["get_by_id_mapper_branch"] = (
		registry_state.source_content_loader_get_by_id_state(0, 0, content_map, mapper_full)["content"] == "mapped-copper"
		and registry_state.source_content_loader_get_by_id_state(0, 2, content_map, mapper_full)["content"] == "mapped-scrap"
		and registry_state.source_content_loader_get_by_id_state(1, 1, content_map, mapper_full)["content"] == "mapped-wall-2"
	)

	# Mapper-branch fallback to ID 0: an id past the
	# mapped length OR a null mapped element returns
	# content_map[type][0] -- NOT null. (id 1 maps
	# to null, id 3 is past the mapped length of 3.)
	proof["get_by_id_mapper_fallback_to_zero"] = (
		registry_state.source_content_loader_get_by_id_state(0, 1, content_map, mapper_full)["content"] == "copper"
		and registry_state.source_content_loader_get_by_id_state(0, 3, content_map, mapper_full)["content"] == "copper"
		and registry_state.source_content_loader_get_by_id_state(1, 2, content_map, mapper_full)["content"] == "stone-wall"
	)

	# Mapper-branch negative id: id < 0 returns null
	# even under a live mapper, before the fallback
	# is considered.
	proof["get_by_id_mapper_negative_is_null"] = (
		registry_state.source_content_loader_get_by_id_state(0, -1, content_map, mapper_full)["content"] == null
		and registry_state.source_content_loader_get_by_id_state(1, -5, content_map, mapper_full)["content"] == null
	)

	# Empty per-type mapper falls through: mapper[0]
	# is [] (length 0), so the triple condition fails
	# and the normal branch answers.
	proof["get_by_id_empty_mapper_falls_through"] = (
		registry_state.source_content_loader_get_by_id_state(0, 1, content_map, mapper_empty_entry)["content"] == "lead"
		and registry_state.source_content_loader_get_by_id_state(0, 5, content_map, mapper_empty_entry)["content"] == null
	)

	# Null per-type mapper entry falls through:
	# mapper[0] is null, so the triple condition
	# fails and the normal branch answers.
	proof["get_by_id_null_mapper_entry_falls_through"] = (
		registry_state.source_content_loader_get_by_id_state(0, 0, content_map, mapper_null_entry)["content"] == "copper"
		and registry_state.source_content_loader_get_by_id_state(0, 2, content_map, mapper_null_entry)["content"] == "scrap"
	)

	# Null mapper uses the normal branch wholesale.
	proof["get_by_id_null_mapper_uses_normal_branch"] = (
		registry_state.source_content_loader_get_by_id_state(0, 2, content_map, null)["content"] == "scrap"
		and registry_state.source_content_loader_get_by_id_state(1, 0, content_map, null)["content"] == "stone-wall"
	)

	# The result is the one-key envelope
	# {"content": Variant}.
	var envelope: Dictionary = registry_state.source_content_loader_get_by_id_state(0, 0, content_map, null)
	proof["get_by_id_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("content")
		and envelope["content"] is String
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderGetByIdProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

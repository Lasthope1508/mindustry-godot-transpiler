extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.blocks() (N2566):
	# ContentLoader.blocks() (ContentLoader.java:284-286):
	#     public Seq<Block> blocks(){
	#         return getBy(ContentType.block);
	#     }
	# A pure delegate into source_content_loader_get_by_state
	# (N2558) with the type ordinal fixed to 1 (block).
	# The proof drives the function with a synthetic frame
	# (no live game state) and pins every trap. The frame
	# below is synthetic: only ordinals 0 (items, for the
	# fixed-ordinal contrast) and 1 (blocks) are populated,
	# so the pins are about order and identity within the
	# frame, not about upstream block ids.
	# TRAP (fixed ordinal): the delegate fixes the ordinal
	# to 1 -- blocks() always returns the block Seq, never
	# another type's Seq. TRAP (id order): loadColors()
	# (ContentLoader.java:143) indexes blocks() by block
	# id, so the first element is the id-0 block and the
	# order is the Seq order. TRAP (alias): Java returns
	# the Seq itself, not a copy -- the returned Array IS
	# the frame entry, so mutating it mutates the frame.
	# TRAP (Seq, not a Block): blocks() returns the whole
	# Seq<Block>, unlike block(int)/block(String).
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the
	# first zero constant in the file -- this proof uses
	# no float literal at all (all numbers are ints or
	# strings).
	var content_map: Array = [
		["copper", "lead"], # 0 item
		["stone-wall", "copper-wall", "duo"], # 1 block
	]

	# Ordinal 1 (block) returns the block Seq.
	proof["blocks_returns_blocks"] = (
		registry_state.source_content_loader_blocks_state(content_map)["contents"] == ["stone-wall", "copper-wall", "duo"]
	)

	# The delegate fixes the ordinal to 1: the result
	# equals getBy(1, map) and differs from getBy(0, map).
	proof["blocks_uses_fixed_block_ordinal"] = (
		registry_state.source_content_loader_blocks_state(content_map)["contents"] == registry_state.source_content_loader_get_by_state(1, content_map)["contents"]
		and registry_state.source_content_loader_blocks_state(content_map)["contents"] != registry_state.source_content_loader_get_by_state(0, content_map)["contents"]
	)

	# Element order is id order: the first element is
	# the id-0 block (the loadColors() trap).
	proof["blocks_returns_first_block_by_id"] = (
		registry_state.source_content_loader_blocks_state(content_map)["contents"][0] == "stone-wall"
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [["copper", "lead"], ["stone-wall"]]
	var alias_got: Array = registry_state.source_content_loader_blocks_state(alias_map)["contents"]
	alias_got.append("copper-wall")
	proof["blocks_returns_same_array"] = (
		alias_map[1].size() == 2
		and alias_map[1][1] == "copper-wall"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["blocks_preserves_element_order"] = (
		registry_state.source_content_loader_blocks_state(content_map)["contents"][0] == "stone-wall"
		and registry_state.source_content_loader_blocks_state(content_map)["contents"][1] == "copper-wall"
		and registry_state.source_content_loader_blocks_state(content_map)["contents"][2] == "duo"
	)

	# The result is the whole Seq<Block>, not a single
	# Block.
	proof["blocks_returns_seq_not_single_block"] = (
		registry_state.source_content_loader_blocks_state(content_map)["contents"] is Array
		and registry_state.source_content_loader_blocks_state(content_map)["contents"].size() == 3
	)

	# An empty block Seq is a live (empty) Seq, never
	# null.
	var empty_map: Array = [["copper"], []]
	proof["blocks_returns_empty_seq_when_no_blocks"] = (
		registry_state.source_content_loader_blocks_state(empty_map)["contents"] == []
		and registry_state.source_content_loader_blocks_state(empty_map)["contents"].size() == 0
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_blocks_state(content_map)
	proof["blocks_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderBlocksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

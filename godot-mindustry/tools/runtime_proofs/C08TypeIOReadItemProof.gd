extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readItem(Reads) (N2650):
	# TypeIO.java:1104-1107:
	# public static Item readItem(Reads read){
	# short id = read.s();
	# return id == -1 ? null : content.item(id);
	# Frame: the GD function receives the
	# already-read short and the item name the
	# frame resolved from content.item(id);
	# -1 means "no item" and the result is null.
	# NOT the plural readItems(Reads) ported by
	# N2611 (the array version).

	var result: Dictionary = state.source_type_io_read_item_state(5, "copper")
	proof["item_minus_one_is_null"] = state.source_type_io_read_item_state(-1, null).get("item") == null
	proof["item_value_is_name"] = result.get("item") == "copper"
	proof["item_is_variant"] = typeof(result.get("item")) == TYPE_STRING
	proof["item_returns_one_key_envelope"] = result.size() == 1 and result.has("item")
	proof["item_result_has_item_key"] = result.has("item")
	var again: Dictionary = state.source_type_io_read_item_state(5, "copper")
	proof["item_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_item_state(5, "copper")
	proof["item_stateless_across_calls"] = third == result
	proof["item_zero_is_name"] = state.source_type_io_read_item_state(0, "scrap").get("item") == "scrap"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadItemProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

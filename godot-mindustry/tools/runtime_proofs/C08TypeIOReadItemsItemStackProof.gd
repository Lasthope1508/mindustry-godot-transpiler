extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readItems(Reads, ItemStack) (N2611):
	# TypeIO.java:971-972:
	# public static ItemStack readItems(Reads read, ItemStack stack){
	# return stack.set(readItem(read), read.i());
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_items_item_stack_state("copper", 5, "lead", 99)
	proof["items_item_stack_item_is_read_value"] = result.get("item") == "copper"
	proof["items_item_stack_amount_is_read_value"] = result.get("amount") == 5
	var other_stack: Dictionary = state.source_type_io_read_items_item_stack_state("copper", 5, "sand", 1)
	proof["items_item_stack_ignores_stack_contents"] = other_stack == result
	proof["items_item_stack_amount_is_int"] = typeof(result.get("amount")) == TYPE_INT
	proof["items_item_stack_item_is_string"] = typeof(result.get("item")) == TYPE_STRING
	proof["items_item_stack_returns_two_key_envelope"] = result.size() == 2 and result.has("item") and result.has("amount")
	var again: Dictionary = state.source_type_io_read_items_item_stack_state("copper", 5, "lead", 99)
	proof["items_item_stack_deterministic"] = again == result
	proof["items_item_stack_not_null"] = result.get("item") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadItemsItemStackProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

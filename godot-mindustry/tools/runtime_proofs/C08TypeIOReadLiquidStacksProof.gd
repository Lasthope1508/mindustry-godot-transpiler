extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readLiquidStacks(Reads) (N2653):
	# TypeIO.java:1002-1010:
	# public static LiquidStack[] readLiquidStacks(Reads read){
	# short count = read.s();
	# LiquidStack[] stacks = new LiquidStack[count];
	# for(int i = 0; i < count; i++){
	# Liquid liquid = readLiquid(read);
	# stacks[i] = new LiquidStack(liquid, read.f());
	# }
	# return stacks;
	# }
	# Frame: the GD function receives the
	# already-read short count and the fully
	# decoded LiquidStack array the nested
	# readLiquid calls would have produced,
	# already read. Each entry is a
	# {"liquid", "amount"} dict; the liquid
	# name is the A1 readLiquid callee's
	# resolved name (N2650).

	var stacks: Array = [{"liquid": "water", "amount": 12.5}, {"liquid": "slag", "amount": 0.0}]
	var result: Dictionary = state.source_type_io_read_liquid_stacks_state(2, stacks)
	proof["liquid_stacks_value_is_array"] = result.get("stacks") == stacks
	proof["liquid_stacks_empty_is_empty"] = state.source_type_io_read_liquid_stacks_state(0, []).get("stacks") == []
	proof["liquid_stacks_is_array"] = typeof(result.get("stacks")) == TYPE_ARRAY
	proof["liquid_stacks_returns_one_key_envelope"] = result.size() == 1 and result.has("stacks")
	proof["liquid_stacks_result_has_stacks_key"] = result.has("stacks")
	var again: Dictionary = state.source_type_io_read_liquid_stacks_state(2, stacks)
	proof["liquid_stacks_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_liquid_stacks_state(2, stacks)
	proof["liquid_stacks_stateless_across_calls"] = third == result
	proof["liquid_stacks_entries_have_amount"] = result.get("stacks")[0].get("amount") == 12.5 and result.get("stacks")[1].get("liquid") == "slag" and result.get("stacks")[1].get("amount") == 0.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadLiquidStacksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

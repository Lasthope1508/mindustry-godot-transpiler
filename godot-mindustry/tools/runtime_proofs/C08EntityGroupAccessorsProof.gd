extends Node

const group_state := preload("res://src/game/SourceEntityGroupState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var empty_map: Dictionary = {}
	var entity_a: Dictionary = {"marker": "a"}
	var entity_b: Dictionary = {"marker": "b"}
	var mapped: Dictionary = {19: entity_a}
	var mapped_alias: Dictionary = mapped
	var opaque_reference: RefCounted = RefCounted.new()
	var disabled: Dictionary = group_state.source_entity_group_mapping_enabled_state(null)
	var enabled_empty: Dictionary = group_state.source_entity_group_mapping_enabled_state(empty_map)
	var enabled_mapped: Dictionary = group_state.source_entity_group_mapping_enabled_state(mapped)
	proof["null_map_disabled"] = disabled["mapping_enabled"] == false
	proof["empty_map_enabled"] = enabled_empty["mapping_enabled"] == true and empty_map.is_empty()
	proof["populated_map_enabled"] = enabled_mapped["mapping_enabled"] == true
	# Opaque identity token: only presence is read; no IntMap implementation claimed.
	proof["opaque_nonnull_reference_enabled"] = group_state.source_entity_group_mapping_enabled_state(opaque_reference)["mapping_enabled"] == true
	proof["map_identity_and_contents_preserved"] = is_same(mapped, mapped_alias) and mapped.size() == 1 and is_same(mapped[19], entity_a) and entity_a == {"marker": "a"}
	# Java Seq allocates capacity32 initially but has zero logical entries.
	# This Array transports logical entries only, not backing allocation slots.
	var array: Array = []
	var array_alias: Array = array
	var empty_result: Dictionary = group_state.source_entity_group_is_empty_state(array)
	var zero_result: Dictionary = group_state.source_entity_group_size_state(array)
	proof["empty_logical_array_is_empty"] = empty_result["is_empty"] == true
	proof["empty_logical_array_size_zero"] = zero_result["size"] == 0
	array.append(entity_a)
	proof["singleton_is_not_empty"] = group_state.source_entity_group_is_empty_state(array)["is_empty"] == false
	proof["singleton_size_one"] = group_state.source_entity_group_size_state(array)["size"] == 1
	array.append(entity_b)
	var multiple: Dictionary = group_state.source_entity_group_size_state(array)
	proof["multiple_size_exact"] = multiple["size"] == 2
	proof["array_and_element_identities_preserved"] = is_same(array, array_alias) and is_same(array[0], entity_a) and is_same(array[1], entity_b)
	proof["queries_do_not_mutate_contents"] = array == [{"marker": "a"}, {"marker": "b"}] and group_state.source_entity_group_is_empty_state(array)["is_empty"] == false
	array.clear()
	proof["queries_observe_current_logical_entries"] = group_state.source_entity_group_size_state(array_alias)["size"] == 0 and group_state.source_entity_group_is_empty_state(array_alias)["is_empty"] == true and entity_a == {"marker": "a"} and entity_b == {"marker": "b"}
	proof["one_key_result_envelopes"] = disabled.keys() == ["mapping_enabled"] and enabled_empty.keys() == ["mapping_enabled"] and empty_result.keys() == ["is_empty"] and zero_result.keys() == ["size"] and multiple.keys() == ["size"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08EntityGroupAccessorsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

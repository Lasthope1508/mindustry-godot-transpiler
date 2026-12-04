extends Node

const group_state := preload("res://src/game/SourceEntityGroupState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	# Tokens model opaque tree references; no QuadTree implementation/occupancy
	# is claimed or inspected by the source helper.
	var empty_token: Dictionary = {}
	var content: Dictionary = {"marker": "retained"}
	var populated_token: Dictionary = {"opaque": content}
	var token_alias: Dictionary = populated_token
	var reference: RefCounted = RefCounted.new()
	var reference_alias: RefCounted = reference
	reference.set_meta("sentinel", content)
	var disabled: Dictionary = group_state.source_entity_group_use_tree_state(null)
	var enabled_empty: Dictionary = group_state.source_entity_group_use_tree_state(empty_token)
	var enabled_populated: Dictionary = group_state.source_entity_group_use_tree_state(populated_token)
	var enabled_reference: Dictionary = group_state.source_entity_group_use_tree_state(reference)
	proof["null_tree_disabled"] = disabled["use_tree"] == false
	proof["empty_allocated_tree_enabled"] = enabled_empty["use_tree"] == true and empty_token.is_empty()
	proof["populated_token_enabled"] = enabled_populated["use_tree"] == true
	proof["token_contents_and_identity_preserved"] = is_same(populated_token, token_alias) and populated_token.size() == 1 and is_same(populated_token["opaque"], content) and content == {"marker": "retained"}
	proof["refcounted_token_enabled"] = enabled_reference["use_tree"] == true
	proof["refcounted_identity_and_contents_preserved"] = is_same(reference, reference_alias) and is_same(reference.get_meta("sentinel"), content) and reference.get_meta_list().size() == 1 and content == {"marker": "retained"}
	proof["repeated_null_and_nonnull_queries"] = group_state.source_entity_group_use_tree_state(null)["use_tree"] == false and group_state.source_entity_group_use_tree_state(empty_token)["use_tree"] == true and group_state.source_entity_group_use_tree_state(reference)["use_tree"] == true
	proof["one_key_bool_envelopes"] = disabled.keys() == ["use_tree"] and enabled_empty.keys() == ["use_tree"] and enabled_populated.keys() == ["use_tree"] and enabled_reference.keys() == ["use_tree"] and typeof(disabled["use_tree"]) == TYPE_BOOL and typeof(enabled_empty["use_tree"]) == TYPE_BOOL and typeof(enabled_populated["use_tree"]) == TYPE_BOOL and typeof(enabled_reference["use_tree"]) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08EntityGroupUseTreeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# DataBundleLoader.unload() (N2754): original_properties entries arrive in ObjectMap iteration order as {bundle, properties} descriptors; GD emits one restore op per entry with identity passthrough, then the clear op. DataBundleLoader is its own Java file; the function lives in SourceModsState with the rest of the mod package.
	var b0: Dictionary = {"id": "b0"}
	var p0: Dictionary = {"k": "v0"}
	var b1: Dictionary = {"id": "b1"}
	var p1: Dictionary = {"k": "v1"}
	var r0: Dictionary = state.source_data_bundle_loader_unload_state([{"bundle": b0, "properties": p0}, {"bundle": b1, "properties": p1}])
	proof["bundle_unload_restores_each"] = r0.get("ops").size() == 3
	proof["bundle_unload_clear_last"] = r0.get("ops")[2] == ["clear"]
	proof["bundle_unload_empty_only_clear"] = state.source_data_bundle_loader_unload_state([]).get("ops") == [["clear"]]
	proof["bundle_unload_order_preserved"] = is_same(r0.get("ops")[0][1], b0) and is_same(r0.get("ops")[1][1], b1)
	proof["bundle_unload_identity_bundle"] = is_same(r0.get("ops")[0][1], b0)
	proof["bundle_unload_identity_properties"] = is_same(r0.get("ops")[0][2], p0) and is_same(r0.get("ops")[1][2], p1)
	proof["bundle_unload_cleared_flag"] = r0.get("cleared") == true
	var r1: Dictionary = state.source_data_bundle_loader_unload_state([{"bundle": b0, "properties": p0}])
	proof["bundle_unload_single_entry"] = r1.get("ops").size() == 2 and r1.get("ops")[1] == ["clear"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataBundleLoaderUnloadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

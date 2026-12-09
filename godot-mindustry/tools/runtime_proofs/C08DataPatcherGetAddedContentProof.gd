extends Node

const patcher_state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- DataPatcher.getAddedContent() (N2631):
# DataPatcher.getAddedContent() (core/src/mindustry/mod/DataPatcher.java):
#     public Seq<Content> getAddedContent(){
#         return addedContent;
# Passthrough Array (the getBy/list precedent): the frame hands the live Seq as an Array; GD returns the same Array without copying or sorting.

	proof["data_patcher_get_added_content_passthrough"] = patcher_state.source_data_patcher_get_added_content_state([{"name": "a"}]).get("added_content") == [{"name": "a"}]
	proof["data_patcher_get_added_content_empty"] = patcher_state.source_data_patcher_get_added_content_state([]).get("added_content") == []
	proof["data_patcher_get_added_content_preserves_order"] = patcher_state.source_data_patcher_get_added_content_state(["x", "y", "z"]).get("added_content") == ["x", "y", "z"]
	proof["data_patcher_get_added_content_two_entries"] = patcher_state.source_data_patcher_get_added_content_state(["a", "b"]).get("added_content").size() == 2
	proof["data_patcher_get_added_content_single_entry"] = patcher_state.source_data_patcher_get_added_content_state(["only"]).get("added_content") == ["only"]
	var result: Dictionary = patcher_state.source_data_patcher_get_added_content_state(["a"])
	proof["data_patcher_get_added_content_returns_array"] = typeof(result.get("added_content")) == TYPE_ARRAY
	proof["data_patcher_get_added_content_result_has_key"] = result.has("added_content")
	proof["data_patcher_get_added_content_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherGetAddedContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

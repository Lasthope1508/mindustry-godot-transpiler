extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a: Dictionary = {"file": "maps/a.msav"}
	var b: Dictionary = {"file": "maps/b.msav"}
	var list: Array = [a]
	var r: Dictionary = state.source_maps_queue_new_preview_state(list, b)
	proof["ops_post"] = r.get("ops") == [["app_post", "preview_list_add"]]
	proof["list_unchanged"] = r.get("preview_list").size() == 1
	proof["queued_identity"] = is_same(r.get("queued"), b)
	proof["copy_not_same"] = not is_same(r.get("preview_list"), list)
	proof["empty_list"] = state.source_maps_queue_new_preview_state([], b).get("preview_list") == []
	proof["input_not_mutated"] = list.size() == 1
	proof["existing_kept"] = is_same(r.get("preview_list")[0], a)
	proof["second_queue"] = is_same(state.source_maps_queue_new_preview_state(list, a).get("queued"), a)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsQueueNewPreviewProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

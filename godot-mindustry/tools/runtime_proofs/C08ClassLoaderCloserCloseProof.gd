extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var url_loader: Dictionary = {"is_url_class_loader": true}
	var result: Dictionary = state.source_class_loader_closer_close_state(url_loader)
	proof["class_loader_closer_url_closes"] = result.get("ops")[0][0] == "close"
	proof["class_loader_closer_non_url_noop"] = state.source_class_loader_closer_close_state({"is_url_class_loader": false}).get("ops").is_empty()
	proof["class_loader_closer_null_noop"] = state.source_class_loader_closer_close_state(null).get("ops").is_empty()
	proof["class_loader_closer_identity"] = is_same(result.get("ops")[0][1], url_loader)
	proof["class_loader_closer_single_op"] = result.get("ops").size() == 1
	proof["class_loader_closer_fresh_ops"] = not is_same(result.get("ops"), state.source_class_loader_closer_close_state(url_loader).get("ops"))
	proof["class_loader_closer_repeat_same"] = result.get("ops") == state.source_class_loader_closer_close_state(url_loader).get("ops")
	proof["class_loader_closer_no_extra"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ClassLoaderCloserCloseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

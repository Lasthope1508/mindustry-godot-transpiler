extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var atlas: Dictionary = {"ovr": "O", "item-copper-full": "TF", "copper-full": "F", "copper": "N", "item-copper": "TN", "copper1": "N1", "item-copper-ui": "UI"}
	var r: Dictionary = state.source_unlockable_content_load_icon_state("copper", "item", "ovr", atlas)
	proof["unlockable_content_load_icon_override_wins"] = r.get("full_icon") == "O"
	proof["unlockable_content_load_icon_full_fallback"] = state.source_unlockable_content_load_icon_state("copper", "item", null, atlas).get("full_icon") == "TF"
	proof["unlockable_content_load_icon_name_fallback"] = state.source_unlockable_content_load_icon_state("copper", "item", null, {"copper": "N", "item-copper": "TN", "copper1": "N1"}).get("full_icon") == "N"
	proof["unlockable_content_load_icon_numbered_last"] = state.source_unlockable_content_load_icon_state("copper", "item", null, {"copper1": "N1"}).get("full_icon") == "N1"
	proof["unlockable_content_load_icon_ui_fallback_full"] = state.source_unlockable_content_load_icon_state("copper", "item", null, {"copper": "N"}).get("ui_icon") == "N"
	proof["unlockable_content_load_icon_ui_present"] = r.get("ui_icon") == "UI"
	proof["unlockable_content_load_icon_find_order"] = r.get("ops")[0].get("name") == "copper1" and r.get("ops")[5].get("name") == "ovr" and r.get("ops")[6].get("name") == "item-copper-ui"
	proof["unlockable_content_load_icon_result_shape"] = r.keys().size() == 3 and r.has("ops") and r.has("full_icon") and r.has("ui_icon")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentLoadIconProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

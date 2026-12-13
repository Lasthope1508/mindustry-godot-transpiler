extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematic.createSteamPreview(String) (N2757, core/src/mindustry/game/Schematic.java)
	var schematic: Dictionary = {"name": "s"}
	var result: Dictionary = state.source_schematic_create_steam_preview_state("/tmp", "42", schematic)
	proof["schematic_create_steam_preview_path"] = result.get("preview") == "/tmp/schematic_preview_42.png"
	proof["schematic_create_steam_preview_single_op"] = result.get("ops").size() == 1
	proof["schematic_create_steam_preview_op_name"] = result.get("ops")[0].get("op") == "save_preview"
	proof["schematic_create_steam_preview_identity"] = is_same(result.get("ops")[0].get("schematic"), schematic)
	proof["schematic_create_steam_preview_op_preview"] = result.get("ops")[0].get("preview") == result.get("preview")
	proof["schematic_create_steam_preview_empty_id"] = state.source_schematic_create_steam_preview_state("/tmp", "", schematic).get("preview") == "/tmp/schematic_preview_.png"
	proof["schematic_create_steam_preview_op_shape"] = result.get("ops")[0].keys() == ["op", "schematic", "preview"]
	proof["schematic_create_steam_preview_result_keys"] = result.keys() == ["preview", "ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicCreateSteamPreviewProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

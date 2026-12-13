extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematic.save() (N2737, core/src/mindustry/game/Schematic.java)
	var schematic_desc: Dictionary = {"name": "core"}
	var r: Dictionary = state.source_schematic_save_state(schematic_desc)
	proof["schematic_save_delegate"] = r.get("delegate") == "save_changes"
	proof["schematic_save_identity"] = is_same(r.get("schematic"), schematic_desc)
	proof["schematic_save_null"] = state.source_schematic_save_state(null).get("schematic") == null
	proof["schematic_save_shape"] = r.keys() == ["delegate", "schematic"]
	proof["schematic_save_repeat"] = state.source_schematic_save_state(schematic_desc) == r
	proof["schematic_save_delegate_string"] = typeof(r.get("delegate")) == TYPE_STRING
	proof["schematic_save_not_load"] = r.get("delegate") != "load"
	var r2: Dictionary = state.source_schematic_save_state(schematic_desc)
	r2["delegate"] = "mutated"
	proof["schematic_save_fresh"] = state.source_schematic_save_state(schematic_desc).get("delegate") == "save_changes"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

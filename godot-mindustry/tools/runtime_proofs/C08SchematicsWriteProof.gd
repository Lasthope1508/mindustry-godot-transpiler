extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var schematic := {"name": "alpha"}
	var file := {"path": "alpha.msch"}
	var r: Dictionary = state.source_schematics_write_state(schematic, file, false)
	proof["schematics_write_ops"] = r.get("ops") == [["file_write", file, false, 1024], ["write_stream", schematic]]
	proof["schematics_write_identity"] = is_same(r.get("ops", [[null, null]])[0][1], file) and is_same(r.get("ops", [[null], [null, null]])[1][1], schematic)
	proof["schematics_write_buffer_args"] = r.get("ops", [[null, null, null, null]])[0][2] == false and r.get("ops", [[null, null, null, null]])[0][3] == 1024
	proof["schematics_write_no_throw"] = r.get("throws") == false
	var r2: Dictionary = state.source_schematics_write_state(schematic, file, true)
	proof["schematics_write_throws_skips_delegate"] = r2.get("throws") == true and r2.get("ops", []).size() == 1
	proof["schematics_write_keys"] = r.keys() == ["ops", "throws"]
	proof["schematics_write_repeatable"] = state.source_schematics_write_state(schematic, file, false).get("ops") == r.get("ops")
	proof["schematics_write_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

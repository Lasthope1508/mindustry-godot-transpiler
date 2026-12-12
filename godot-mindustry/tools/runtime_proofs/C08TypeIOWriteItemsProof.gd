extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeItems(Writes, ItemStack) (N2713):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_items_state(false, false, 9, 30)
	proof["type_io_write_items_case_a"] = result.get("ops") == [["s", 9], ["i", 30]] and result.get("throws") == false
	proof["type_io_write_items_case_b"] = state.source_type_io_write_items_state(false, true, 0, 5).get("ops") == [["s", -1], ["i", 5]]
	proof["type_io_write_items_case_c"] = state.source_type_io_write_items_state(true, false, 9, 30) == {"ops": [], "throws": true}
	proof["type_io_write_items_case_d"] = state.source_type_io_write_items_state(false, false, 40000, 3000000000).get("ops") == [["s", -25536], ["i", -1294967296]]
	proof["type_io_write_items_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_items_deterministic"] = state.source_type_io_write_items_state(false, false, 9, 30) == result
	proof["type_io_write_items_stateless"] = state.source_type_io_write_items_state(false, false, 9, 30) == result
	proof["type_io_write_items_case_e"] = state.source_type_io_write_items_state(false, true, 0, 5).get("ops") == state.source_type_io_write_items_state(false, false, -1, 5).get("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteItemsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

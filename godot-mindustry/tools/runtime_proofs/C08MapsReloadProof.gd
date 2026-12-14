extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a: Dictionary = {"name": "a", "texture": "tex_a"}
	var b: Dictionary = {"name": "b", "texture": null}
	var c: Dictionary = {"name": "c", "texture": "tex_c"}
	var r: Dictionary = state.source_maps_reload_state([a, b, c])
	proof["reload_disposes_present"] = r.get("disposed") == ["a", "c"]
	proof["reload_skips_null_texture"] = not r.get("disposed", []).has("b")
	proof["reload_clears_maps"] = r.get("maps", [1]).is_empty()
	var ops: Array = r.get("ops", [])
	proof["reload_load_last"] = ops.size() == 4 and ops[2] == ["maps_clear"] and ops[3] == ["load"]
	var empty: Dictionary = state.source_maps_reload_state([])
	proof["reload_empty"] = empty.get("disposed", [1]).is_empty() and empty.get("ops") == [["maps_clear"], ["load"]]
	var dup: Dictionary = state.source_maps_reload_state([a, a])
	proof["reload_same_map_once"] = dup.get("disposed") == ["a"]
	proof["reload_order_preserved"] = ops[0] == ["texture_dispose", "a"] and ops[1] == ["texture_dispose", "c"]
	proof["reload_input_not_mutated"] = a.get("texture") == "tex_a" and b.get("texture") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsReloadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

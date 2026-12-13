extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a: Dictionary = {"file": "maps/a.msav", "texture": "tex-a"}
	var b: Dictionary = {"file": "maps/b.msav", "texture": null}
	var maps: Array = [a, b]
	var r: Dictionary = state.source_maps_remove_map_state(maps, a)
	proof["texture_disposed"] = r.get("texture_disposed") == true and r.get("map").get("texture") == null
	proof["ops_order"] = r.get("ops") == [["texture_dispose"], ["texture_null"], ["maps_remove"], ["file_delete", "maps/a.msav"]]
	proof["removed_from_list"] = r.get("removed") == true and r.get("maps").size() == 1
	proof["identity_kept"] = is_same(r.get("maps")[0], b)
	var r2: Dictionary = state.source_maps_remove_map_state(maps, b)
	proof["no_texture_no_dispose"] = r2.get("texture_disposed") == false and r2.get("ops") == [["maps_remove"], ["file_delete", "maps/b.msav"]]
	var ghost: Dictionary = {"file": "maps/g.msav", "texture": null}
	var r3: Dictionary = state.source_maps_remove_map_state(maps, ghost)
	proof["absent_still_deletes"] = r3.get("removed") == false and r3.get("maps").size() == 2 and r3.get("ops") == [["maps_remove"], ["file_delete", "maps/g.msav"]]
	var dup: Dictionary = state.source_maps_remove_map_state([a, a, b], a)
	proof["duplicate_first_removed"] = dup.get("maps").size() == 2 and is_same(dup.get("maps")[0], a)
	proof["input_not_mutated"] = maps.size() == 2 and a.get("texture") == "tex-a"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsRemoveMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

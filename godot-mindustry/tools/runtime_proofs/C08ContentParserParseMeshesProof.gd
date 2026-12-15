extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var planet: Dictionary = {"token": "serpulo"}
	var m0: Dictionary = {"token": "a"}
	var m1: Dictionary = {"token": "b"}
	var r0: Dictionary = state.source_content_parser_parse_meshes_state(planet, [m0, m1])
	proof["parse_meshes_size"] = r0.get("meshes").size() == 2
	proof["parse_meshes_order"] = r0.get("meshes")[0].get("token") == "a" and r0.get("meshes")[1].get("token") == "b"
	proof["parse_meshes_identity"] = is_same(r0.get("meshes")[0], m0) and is_same(r0.get("meshes")[1], m1)
	proof["parse_meshes_visited_indices"] = r0.get("visited") == [0, 1]
	var r1: Dictionary = state.source_content_parser_parse_meshes_state(planet, [])
	proof["parse_meshes_empty"] = r1.get("meshes").is_empty() and r1.get("visited").is_empty() and r1.get("ops").is_empty()
	proof["parse_meshes_planet_identity"] = is_same(r0.get("ops")[0][1], planet)
	proof["parse_meshes_ops"] = r0.get("ops").size() == 2 and r0.get("ops")[1][0] == "parse_mesh" and r0.get("ops")[1][2] == 1
	var r2: Dictionary = state.source_content_parser_parse_meshes_state(planet, [m0])
	proof["parse_meshes_single"] = r2.get("meshes").size() == 1 and r2.get("visited") == [0]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserParseMeshesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

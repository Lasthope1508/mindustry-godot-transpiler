extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var planet: Dictionary = {"token": "serpulo"}
	var arr: Array = [{"token": "a"}]
	var r0: Dictionary = state.source_content_parser_parse_mesh_single_state(planet, {"is_array": true, "array_meshes": arr})
	proof["parse_mesh_single_array_multi"] = r0.get("mesh").get("type") == "MultiMesh" and is_same(r0.get("mesh").get("meshes"), arr)
	var r1: Dictionary = state.source_content_parser_parse_mesh_single_state(planet, {"values": {}})
	proof["parse_mesh_single_noise_defaults"] = r1.get("mesh").get("type") == "NoiseMesh" and r1.get("mesh").get("seed") == 0 and r1.get("mesh").get("divisions") == 1 and r1.get("mesh").get("radius") == 1.0 and r1.get("mesh").get("color1") == [1.0, 1.0, 1.0, 1.0]
	var r2: Dictionary = state.source_content_parser_parse_mesh_single_state(planet, {"values": {"type": "hexSkyMesh"}})
	proof["parse_mesh_single_capitalize_type"] = r2.get("mesh").get("type") == "HexSkyMesh" and r2.get("mesh").get("divisions") == 3
	var r3: Dictionary = state.source_content_parser_parse_mesh_single_state(planet, {"values": {"color": "ff0000", "color2": "00ff0080"}})
	proof["parse_mesh_single_color_fallback"] = r3.get("mesh").get("color1") == [1.0, 0.0, 0.0, 1.0] and r3.get("mesh").get("color2")[3] == 128.0 / 255.0
	var r4: Dictionary = state.source_content_parser_parse_mesh_single_state(planet, {"values": {"type": "SunMesh"}, "colors": ["000000", "ffffff"]})
	proof["parse_mesh_single_sun_colors"] = r4.get("mesh").get("colors").size() == 2 and r4.get("mesh").get("colors")[1] == [1.0, 1.0, 1.0, 1.0]
	var inner: Dictionary = {"token": "inner"}
	var mat: Dictionary = {"token": "mat"}
	var r5: Dictionary = state.source_content_parser_parse_mesh_single_state(planet, {"values": {"type": "MatMesh"}, "mesh": inner, "mat": mat})
	proof["parse_mesh_single_mat_mesh"] = is_same(r5.get("mesh").get("mesh"), inner) and is_same(r5.get("mesh").get("mat"), mat)
	var r6: Dictionary = state.source_content_parser_parse_mesh_single_state(planet, {"values": {"type": "bogus"}})
	proof["parse_mesh_single_unknown_throws"] = r6.get("throws") and r6.get("error_message") == "Unknown mesh type: Bogus"
	var r7: Dictionary = state.source_content_parser_parse_mesh_single_state(planet, {"values": {"type": "HexSkyMesh", "speed": 2.5, "color": "#0000ff"}})
	proof["parse_mesh_single_hex_sky"] = r7.get("mesh").get("speed") == 2.5 and r7.get("mesh").get("color") == [0.0, 0.0, 1.0, 1.0]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserParseMeshSingleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

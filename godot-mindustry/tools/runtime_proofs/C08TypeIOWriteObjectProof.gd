extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeObject(Writes, Object) (N2876):
	# op-list descriptor write-frame F1: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_object_state({"kind": "integer", "value": -2147483648})
	var zero := 0.0
	var neg_zero := -zero
	var big_int_seq: Array = []
	big_int_seq.resize(1001)
	big_int_seq.fill(0)
	var big_points: Array = []
	big_points.resize(256)
	big_points.fill({"is_null": false, "x": 0, "y": 0})
	var big_bytes: Array = []
	big_bytes.resize(40001)
	big_bytes.fill(0)
	var nested: Dictionary = state.source_type_io_write_object_state({"kind": "object_array", "objects": [{"kind": "integer", "value": 7}, {"kind": "unknown", "class_name": "class foo.Bar"}, {"kind": "null"}]})
	proof["type_io_write_object_case_a"] = state.source_type_io_write_object_state({"kind": "null"}) == {"ops": [["b", 0]], "throws": false, "error": ""} and result == {"ops": [["b", 1], ["i", -2147483648]], "throws": false, "error": ""} and state.source_type_io_write_object_state({"kind": "long", "value": 9223372036854775807}).get("ops") == [["b", 2], ["l", 9223372036854775807]] and state.source_type_io_write_object_state({"kind": "float", "value": 0.1}).get("ops") == [["b", 3], ["f", PackedFloat32Array([0.1])[0]]] and state.source_type_io_write_object_state({"kind": "string", "text": ""}).get("ops") == [["b", 4], ["b", 1], ["str", ""]] and state.source_type_io_write_object_state({"kind": "boolean", "value": true}).get("ops") == [["b", 10], ["bool", true]] and state.source_type_io_write_object_state({"kind": "double", "value": 0.1}).get("ops") == [["b", 11], ["d", 0.1]]
	proof["type_io_write_object_case_b"] = state.source_type_io_write_object_state({"kind": "content", "content_type_ordinal": 13, "id": 300}).get("ops") == [["b", 5], ["b", 13], ["s", 300]] and state.source_type_io_write_object_state({"kind": "int_seq", "items": [1, -2]}).get("ops") == [["b", 6], ["s", 2], ["i", 1], ["i", -2]] and state.source_type_io_write_object_state({"kind": "point2", "x": -1, "y": 65537}).get("ops") == [["b", 7], ["i", -1], ["i", 65537]] and state.source_type_io_write_object_state({"kind": "point2_array", "points": [{"is_null": false, "x": -1, "y": -1}, {"is_null": false, "x": 1, "y": 2}]}).get("ops") == [["b", 8], ["b", 2], ["i", -1], ["i", 65538]] and state.source_type_io_write_object_state({"kind": "tech_node", "content_type_ordinal": 1, "content_id": 42}).get("ops") == [["b", 9], ["b", 1], ["s", 42]] and state.source_type_io_write_object_state({"kind": "tech_node", "content_is_null": true}) == {"ops": [["b", 9]], "throws": true, "error": "NullPointerException"}
	proof["type_io_write_object_case_c"] = state.source_type_io_write_object_state({"kind": "building", "pos": 12345}).get("ops") == [["b", 12], ["i", 12345]] and state.source_type_io_write_object_state({"kind": "building_box", "pos": -1}).get("ops") == [["b", 12], ["i", -1]] and state.source_type_io_write_object_state({"kind": "laccess", "ordinal": 40000}).get("ops") == [["b", 13], ["s", -25536]] and state.source_type_io_write_object_state({"kind": "byte_array", "bytes": [0, 127, 128, 255]}).get("ops") == [["b", 14], ["i", 4], ["bytes", [0, 127, -128, -1]]] and state.source_type_io_write_object_state({"kind": "boolean_array", "values": [true, false]}).get("ops") == [["b", 16], ["i", 2], ["bool", true], ["bool", false]] and state.source_type_io_write_object_state({"kind": "unit", "id": 9}).get("ops") == [["b", 17], ["i", 9]] and state.source_type_io_write_object_state({"kind": "unit_box", "id": 10}).get("ops") == [["b", 17], ["i", 10]]
	proof["type_io_write_object_case_d"] = state.source_type_io_write_object_state({"kind": "vec2_array", "vecs": [{"is_null": false, "x": 1.5, "y": neg_zero}]}).get("ops")[0] == ["b", 18] and state.source_type_io_write_object_state({"kind": "vec2", "x": 0.1, "y": -2.25}).get("ops") == [["b", 19], ["f", PackedFloat32Array([0.1])[0]], ["f", -2.25]] and state.source_type_io_write_object_state({"kind": "team", "id": 200}).get("ops") == [["b", 20], ["b", -56]] and state.source_type_io_write_object_state({"kind": "int_array", "ints": [3, -4]}).get("ops") == [["b", 21], ["s", 2], ["i", 3], ["i", -4]] and state.source_type_io_write_object_state({"kind": "unit_command", "id": 5}).get("ops") == [["b", 23], ["s", 5]] and state.source_type_io_write_object_state({"kind": "bullet"}).get("ops") == [["b", 0]] and state.source_type_io_write_object_state({"kind": "seq"}).get("ops") == [["b", 0]]
	proof["type_io_write_object_envelope"] = result.size() == 3 and result.has("ops") and result.has("throws") and result.has("error")
	proof["type_io_write_object_deterministic"] = state.source_type_io_write_object_state({"kind": "integer", "value": -2147483648}) == result
	proof["type_io_write_object_stateless"] = state.source_type_io_write_object_state({"kind": "integer", "value": -2147483648}) == result
	proof["type_io_write_object_case_e"] = nested == {"ops": [["b", 22], ["i", 3], ["b", 1], ["i", 7]], "throws": true, "error": "IllegalArgumentException: Unknown object type: class foo.Bar"} and state.source_type_io_write_object_state({"kind": "unknown", "class_name": "class foo.Bar"}) == {"ops": [], "throws": true, "error": "IllegalArgumentException: Unknown object type: class foo.Bar"} and state.source_type_io_write_object_state({"kind": "int_seq", "items": big_int_seq}) == {"ops": [], "throws": true, "error": "ArcRuntimeException: Array size too large: 1001"} and state.source_type_io_write_object_state({"kind": "point2_array", "points": big_points}).get("error") == "ArcRuntimeException: Array size too large: 256" and state.source_type_io_write_object_state({"kind": "byte_array", "bytes": big_bytes}).get("error") == "ArcRuntimeException: Array size too large: 40001" and state.source_type_io_write_object_state({"kind": "point2_array", "points": [{"is_null": false, "x": 0, "y": 0}, {"is_null": true}]}) == {"ops": [["b", 8], ["b", 2], ["i", 0]], "throws": true, "error": "NullPointerException"}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteObjectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

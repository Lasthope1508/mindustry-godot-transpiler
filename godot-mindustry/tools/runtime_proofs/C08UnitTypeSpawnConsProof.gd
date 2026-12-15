extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var team: Dictionary = {"id": "team"}
	var cons: Dictionary = {"id": "cons"}
	var single_type: Dictionary = {"name": "mono", "segment_units": 1, "segment_spacing": 10.0, "segment_unit": null, "segment_end_unit": null}
	var u0: Dictionary = {"id": 0}
	var single: Dictionary = state.source_unit_type_spawn_cons_state(single_type, team, 100.0, 50.0, 0.0, cons, true, true, [u0])
	proof["unit_type_spawn_cons_single"] = single.get("units").size() == 1 and u0.get("x") == 100.0 and u0.get("y") == 50.0 and single.get("offset_x") == 0.0
	var seg_type: Dictionary = {"name": "seg", "segment_units": 2, "segment_spacing": 10.0, "segment_unit": null, "segment_end_unit": null}
	var a: Dictionary = {"id": "a"}
	var b: Dictionary = {"id": "b"}
	var c: Dictionary = {"id": "c"}
	var chain: Dictionary = state.source_unit_type_spawn_cons_state(seg_type, team, 100.0, 50.0, 0.0, cons, true, true, [a, b, c])
	proof["unit_type_spawn_cons_chain"] = chain.get("units").size() == 3 and a.get("x") == 110.0 and b.get("x") == 100.0 and c.get("x") == 90.0 and chain.get("offset_x") == 10.0
	var d: Dictionary = {"id": "d"}
	var e: Dictionary = {"id": "e"}
	var f: Dictionary = {"id": "f"}
	var nocons: Dictionary = state.source_unit_type_spawn_cons_state(seg_type, team, 0.0, 0.0, 0.0, null, true, true, [d, e, f])
	var cons_ops: int = 0
	for op in nocons.get("ops"):
		if op.get("op") == "cons_get":
			cons_ops += 1
	proof["unit_type_spawn_cons_no_cons"] = cons_ops == 0 and nocons.get("units").size() == 3
	var g: Dictionary = {"id": "g"}
	var h: Dictionary = {"id": "h"}
	var i2: Dictionary = {"id": "i"}
	var nosample: Dictionary = state.source_unit_type_spawn_cons_state(seg_type, team, 100.0, 50.0, 0.0, cons, false, true, [g, h, i2])
	proof["unit_type_spawn_cons_sample_not_segmentc"] = nosample.get("offset_x") == 0.0 and g.get("x") == 100.0 and h.get("x") == 90.0 and i2.get("x") == 80.0
	var j: Dictionary = {"id": "j"}
	var noout: Dictionary = state.source_unit_type_spawn_cons_state(seg_type, team, 100.0, 50.0, 0.0, cons, true, false, [j])
	proof["unit_type_spawn_cons_out_not_segmentc"] = noout.get("units").size() == 1 and j.get("x") == 110.0
	var end_type: Dictionary = {"name": "end"}
	var with_end: Dictionary = {"name": "seg", "segment_units": 2, "segment_spacing": 10.0, "segment_unit": null, "segment_end_unit": end_type}
	var k: Dictionary = {"id": "k"}
	var l: Dictionary = {"id": "l"}
	var m2: Dictionary = {"id": "m"}
	var endr: Dictionary = state.source_unit_type_spawn_cons_state(with_end, team, 0.0, 0.0, 0.0, null, true, true, [k, l, m2])
	proof["unit_type_spawn_cons_end_unit"] = is_same(l.get("type"), with_end) and is_same(m2.get("type"), end_type) and endr.get("units").size() == 3
	var n: Dictionary = {"id": "n"}
	var o: Dictionary = {"id": "o"}
	var p: Dictionary = {"id": "p"}
	var rot: Dictionary = state.source_unit_type_spawn_cons_state(seg_type, team, 0.0, 0.0, 90.0, null, true, true, [n, o, p])
	proof["unit_type_spawn_cons_rotation_90"] = absf(float(n.get("y")) - 10.0) < 0.001 and absf(float(o.get("y"))) < 0.001 and absf(float(p.get("y")) + 10.0) < 0.001
	proof["unit_type_spawn_cons_segment_unit_fallback"] = is_same(b.get("type"), seg_type) and is_same(c.get("type"), seg_type)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeSpawnConsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

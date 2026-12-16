extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var floor_in: Array = []
	var block_in: Array = []
	var surface: Array = []
	var solid: Array = []
	var n1: Array = []
	var n2: Array = []
	var cf: Array = []
	var cw: Array = []
	for i in range(400):
		floor_in.append("sand")
		block_in.append("air")
		surface.append(true)
		solid.append(true)
		n1.append(0.9)
		n2.append(0.9)
		cf.append(true)
		cw.append(true)
	surface[100] = false
	solid[5] = false
	cf[10] = false
	var r: Dictionary = state.source_basic_generator_tech_blocks_state(20, 20, floor_in, block_in, surface, "panel3", "panel4", "metal", solid, n1, n2, cf, cw)
	proof["corner_floor2"] = r.get("floor")[0] == "panel4"
	proof["edge_floor1"] = r.get("floor")[200] == "panel3"
	proof["dst_strict_pair"] = r.get("floor")[80] == "panel3" and r.get("floor")[60] == "panel4"
	proof["chance_floor_false_wall"] = r.get("floor")[10] == "sand" and r.get("block")[10] == "metal"
	proof["nonsolid_no_wall"] = r.get("block")[5] == "air" and r.get("floor")[5] == "panel3"
	proof["no_surface_skip"] = r.get("floor")[100] == "sand" and r.get("block")[100] == "air"
	proof["evaluated_counts"] = r.get("chance_floor_evaluated") == 75 and r.get("chance_wall_evaluated") == 74
	var n1b: Array = []
	for i in range(400):
		n1b.append(0.63)
	var r2: Dictionary = state.source_basic_generator_tech_blocks_state(20, 20, floor_in, block_in, surface, "panel3", "panel4", "metal", solid, n1b, n2, cf, cw)
	proof["section_gate_strict"] = r2.get("chance_floor_evaluated") == 0 and r.get("floor")[210] == "sand"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorTechBlocksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var result: Dictionary = {"planet": "serpulo"}
	var ok: Dictionary = state.source_map_rules_state(result)
	proof["new_rules_first"] = ok.get("ops")[0] == ["new_rules"]
	proof["delegate_second"] = ok.get("ops")[1] == ["rules"]
	proof["result_identity"] = is_same(ok.get("rules"), result)
	proof["base_fresh"] = ok.get("base_fresh") == true
	proof["ops_exact"] = ok.get("ops").size() == 2
	proof["empty_result_ok"] = state.source_map_rules_state({}).get("rules").is_empty()
	proof["independent_calls"] = state.source_map_rules_state({"x": 1}).get("rules").get("x") == 1
	proof["no_extra_ops"] = state.source_map_rules_state(result).get("ops") == [["new_rules"], ["rules"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

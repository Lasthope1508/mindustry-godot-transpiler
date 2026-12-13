extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var rules: Dictionary = {"planet": "serpulo", "waves": true}
	var r: Dictionary = state.source_map_apply_rules_state("attack", rules)
	proof["ops_order"] = r.get("ops") == [["mode_apply", "attack"], ["rules"]]
	proof["rules_identity"] = is_same(r.get("rules"), rules)
	proof["mode_echo"] = r.get("mode") == "attack"
	proof["survival_mode"] = state.source_map_apply_rules_state("survival", rules).get("ops")[0] == ["mode_apply", "survival"]
	proof["pvp_mode"] = state.source_map_apply_rules_state("pvp", rules).get("mode") == "pvp"
	proof["rules_content_kept"] = r.get("rules").get("planet") == "serpulo"
	proof["ops_size"] = r.get("ops").size() == 2
	proof["input_not_mutated"] = rules.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapApplyRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var stats: Dictionary = {"intialized": true, "entries": ["a"]}
	var r: Dictionary = state.source_unlockable_content_set_stats_state(stats)
	proof["unlockable_content_set_stats_no_ops"] = r.get("ops") == []
	proof["unlockable_content_set_stats_identity"] = is_same(r.get("stats"), stats)
	proof["unlockable_content_set_stats_unchanged"] = stats == {"intialized": true, "entries": ["a"]}
	var empty: Dictionary = {}
	var re: Dictionary = state.source_unlockable_content_set_stats_state(empty)
	proof["unlockable_content_set_stats_empty"] = re.get("ops") == [] and is_same(re.get("stats"), empty)
	var r2: Dictionary = state.source_unlockable_content_set_stats_state(stats)
	proof["unlockable_content_set_stats_repeat"] = r2.get("ops") == [] and is_same(r2.get("stats"), stats)
	proof["unlockable_content_set_stats_intialized_kept"] = r.get("stats").get("intialized") == true
	proof["unlockable_content_set_stats_fresh_ops"] = not is_same(r.get("ops"), r2.get("ops"))
	proof["unlockable_content_set_stats_result_shape"] = r.keys().size() == 2 and r.has("stats") and r.has("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentSetStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

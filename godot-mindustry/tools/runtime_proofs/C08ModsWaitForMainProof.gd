extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.waitForMain(Runnable) (N2754): run/interrupt outcomes are precomputed flags; GD emits post then count-down ops, models the run-throws path as blocked (countDown is skipped in Java, so latch.await() never returns), and the interrupted await as a RuntimeException throw.
	var r0: Dictionary = state.source_mods_wait_for_main_state(false, false)
	proof["wait_for_main_posts_and_counts_down"] = r0.get("ops") == [["post_run"], ["count_down"]]
	proof["wait_for_main_normal_no_throw"] = r0.get("throws") == false
	var r1: Dictionary = state.source_mods_wait_for_main_state(false, true)
	proof["wait_for_main_interrupted_throws"] = r1.get("throws") == true and r1.get("ops") == [["post_run"], ["count_down"]]
	var r2: Dictionary = state.source_mods_wait_for_main_state(true, false)
	proof["wait_for_main_run_throws_blocked"] = r2.get("blocked") == true and r2.get("throws") == false
	proof["wait_for_main_run_throws_no_count_down"] = r2.get("ops") == [["post_run"]]
	var r3: Dictionary = state.source_mods_wait_for_main_state(true, true)
	proof["wait_for_main_blocked_beats_interrupt"] = r3.get("blocked") == true and r3.get("throws") == false
	proof["wait_for_main_ops_order"] = r0.get("ops")[0] == ["post_run"] and r0.get("ops")[1] == ["count_down"]
	proof["wait_for_main_not_blocked_normal"] = r0.get("blocked") == false and r1.get("blocked") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsWaitForMainProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

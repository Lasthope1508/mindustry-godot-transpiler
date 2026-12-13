extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.filterMessage(Player, String) (N2751): chat-filter result list: filter_results holds each ChatFilter.filter(player, current) result precomputed in ch
	var player := {"name": "p1"}
	var r0: Dictionary = state.source_administration_filter_message_state(player, "hello", [])
	proof["filter_no_filters_returns_message"] = r0.get("message") == "hello" and r0.get("filters_evaluated") == 0
	var r1: Dictionary = state.source_administration_filter_message_state(player, "hello", ["a", "b"])
	proof["filter_chain_applies_in_order"] = r1.get("message") == "b" and r1.get("filters_evaluated") == 2
	var results: Array = ["a", null, "c"]
	var r2: Dictionary = state.source_administration_filter_message_state(player, "hello", results)
	proof["filter_null_suppresses"] = r2.get("message") == null and r2.get("filters_evaluated") == 2
	var r3: Dictionary = state.source_administration_filter_message_state(player, "hello", [null, "x"])
	proof["filter_first_null_suppresses"] = r3.get("message") == null and r3.get("filters_evaluated") == 1
	var r4: Dictionary = state.source_administration_filter_message_state(player, "hello", [""])
	proof["filter_empty_string_not_suppressed"] = r4.get("message") == "" and r4.get("filters_evaluated") == 1
	proof["filter_player_identity"] = is_same(r1.get("player"), player)
	var r5: Dictionary = state.source_administration_filter_message_state(player, null, [])
	proof["filter_null_message_no_filters"] = r5.get("message") == null and r5.get("filters_evaluated") == 0
	proof["filter_results_not_mutated"] = results.size() == 3 and results[0] == "a" and results[2] == "c"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationFilterMessageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

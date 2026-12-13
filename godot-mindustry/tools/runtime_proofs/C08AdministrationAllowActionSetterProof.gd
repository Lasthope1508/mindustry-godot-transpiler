extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.allowAction(Player, ActionType, Cons<PlayerAction>) (N2751): player/action descriptor + filter-result list; null player is always allowed (setter not called, no filter eva
	var player := {"name": "p1"}
	var tile := {"x": 3}
	var r_null: Dictionary = state.source_administration_allow_action_setter_state(null, "break", {"tile": tile}, [false])
	proof["allow_null_player_always"] = r_null.get("allowed") == true and r_null.get("setter_called") == false and r_null.get("filters_evaluated") == 0 and r_null.get("action") == null
	var r1: Dictionary = state.source_administration_allow_action_setter_state(player, "break", {"tile": tile}, [true, true])
	proof["allow_all_filters_pass"] = r1.get("allowed") == true and r1.get("filters_evaluated") == 2
	var r2: Dictionary = state.source_administration_allow_action_setter_state(player, "break", {}, [false, true])
	proof["allow_first_reject_short_circuits"] = r2.get("allowed") == false and r2.get("filters_evaluated") == 1
	var r3: Dictionary = state.source_administration_allow_action_setter_state(player, "break", {}, [true, false, true])
	proof["allow_later_reject"] = r3.get("allowed") == false and r3.get("filters_evaluated") == 2
	var r4: Dictionary = state.source_administration_allow_action_setter_state(player, "break", {}, [])
	proof["allow_no_filters"] = r4.get("allowed") == true and r4.get("setter_called") == true and r4.get("filters_evaluated") == 0
	proof["allow_action_fields"] = is_same(r1.get("action", {}).get("player"), player) and r1.get("action", {}).get("type") == "break" and is_same(r1.get("action", {}).get("tile"), tile)
	var r5: Dictionary = state.source_administration_allow_action_setter_state(player, "break", {"type": "place"}, [true])
	proof["allow_setter_overwrites_type"] = r5.get("action", {}).get("type") == "place"
	proof["allow_action_freed_both_paths"] = r1.get("action_freed") == true and r2.get("action_freed") == true and r_null.get("action_freed") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationAllowActionSetterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

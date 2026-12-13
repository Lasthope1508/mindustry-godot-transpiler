extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>) (N2751): player/action descriptor + filter-result list; allowAction/4 delegates the sibling source_administration_allow
	var player := {"name": "p1"}
	var tile := {"x": 3}
	var other_tile := {"x": 9}
	var r_null: Dictionary = state.source_administration_allow_action_state(null, "break", tile, {}, [false])
	proof["allow4_null_player_always"] = r_null.get("allowed") == true and r_null.get("setter_called") == false and r_null.get("filters_evaluated") == 0
	var r1: Dictionary = state.source_administration_allow_action_state(player, "break", tile, {}, [true, true])
	proof["allow4_tile_set_on_action"] = is_same(r1.get("action", {}).get("tile"), tile)
	var r2: Dictionary = state.source_administration_allow_action_state(player, "break", tile, {"tile": other_tile}, [true])
	proof["allow4_outer_setter_overwrites_tile"] = is_same(r2.get("action", {}).get("tile"), other_tile)
	var r3: Dictionary = state.source_administration_allow_action_state(player, "break", tile, {}, [true, false, true])
	proof["allow4_reject_short_circuits"] = r3.get("allowed") == false and r3.get("filters_evaluated") == 2
	proof["allow4_all_pass"] = r1.get("allowed") == true and r1.get("filters_evaluated") == 2
	proof["allow4_player_type_identity"] = is_same(r1.get("action", {}).get("player"), player) and r1.get("action", {}).get("type") == "break"
	var r4: Dictionary = state.source_administration_allow_action_state(player, "break", tile, {}, [])
	proof["allow4_no_filters_setter_called"] = r4.get("allowed") == true and r4.get("setter_called") == true and r4.get("filters_evaluated") == 0
	proof["allow4_action_freed"] = r1.get("action_freed") == true and r3.get("action_freed") == true and r_null.get("action_freed") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationAllowActionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

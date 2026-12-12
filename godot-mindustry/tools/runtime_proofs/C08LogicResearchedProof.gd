extends Node

const state := preload("res://src/game/SourceGameLoopRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var fresh: Dictionary = state.source_logic_researched_state({"is_unlockable": true, "name": "duo"}, false, [])
	proof["new_unlock_fires"] = fresh.get("researched") == ["duo"] and fresh.get("unlock_event_fired") == true and fresh.get("added") == true
	var known: Dictionary = state.source_logic_researched_state({"is_unlockable": true, "name": "duo"}, true, [])
	proof["already_unlocked_no_event"] = known.get("researched") == ["duo"] and known.get("unlock_event_fired") == false and known.get("event_content") == null
	var plain: Dictionary = state.source_logic_researched_state({"is_unlockable": false, "name": "copper"}, false, ["duo"])
	proof["non_unlockable_noop"] = plain.get("researched") == ["duo"] and plain.get("added") == false and plain.get("unlock_event_fired") == false
	var nullc: Dictionary = state.source_logic_researched_state(null, false, ["duo"])
	proof["null_content_noop"] = nullc.get("researched") == ["duo"] and nullc.get("added") == false
	var dup: Dictionary = state.source_logic_researched_state({"is_unlockable": true, "name": "duo"}, false, ["duo"])
	proof["duplicate_set_kept"] = dup.get("researched") == ["duo"] and dup.get("added") == false and dup.get("unlock_event_fired") == true
	var input_list: Array = ["scatter"]
	state.source_logic_researched_state({"is_unlockable": true, "name": "duo"}, false, input_list)
	proof["input_not_mutated"] = input_list == ["scatter"]
	proof["event_content_name"] = fresh.get("event_content") == "duo"
	var ordered: Dictionary = state.source_logic_researched_state({"is_unlockable": true, "name": "duo"}, false, ["scatter", "hail"])
	proof["order_preserved"] = ordered.get("researched") == ["scatter", "hail", "duo"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LogicResearchedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

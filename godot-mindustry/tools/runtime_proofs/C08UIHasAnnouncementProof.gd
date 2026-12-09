extends Node

const ui_state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UI.hasAnnouncement() (N2628):
	#     public boolean hasAnnouncement(){
	#         return lastAnnouncement != null && lastAnnouncement.parent != null;
	#     }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# Both present means an announcement is showing.
	proof["has_announcement_both_true"] = ui_state.source_ui_has_announcement_state(true, true).get("has_announcement") == true

	# No announcement means none showing.
	proof["has_announcement_no_announcement"] = ui_state.source_ui_has_announcement_state(false, true).get("has_announcement") == false

	# An unattached announcement is not showing.
	proof["has_announcement_no_parent"] = ui_state.source_ui_has_announcement_state(true, false).get("has_announcement") == false

	# Neither present means none showing.
	proof["has_announcement_neither"] = ui_state.source_ui_has_announcement_state(false, false).get("has_announcement") == false

	# The result is a real bool.
	var result: Dictionary = ui_state.source_ui_has_announcement_state(true, true)
	proof["has_announcement_result_is_bool"] = typeof(result.get("has_announcement")) == TYPE_BOOL

	# The result carries exactly the one envelope key.
	proof["has_announcement_returns_one_key_envelope"] = result.size() == 1 and result.has("has_announcement")

	# The result carries the has_announcement key.
	proof["has_announcement_result_has_has_announcement_key"] = result.has("has_announcement")

	# The function is deterministic.
	proof["has_announcement_deterministic"] = ui_state.source_ui_has_announcement_state(true, true) == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UIHasAnnouncementProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

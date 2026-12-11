extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.addChatFilter(ChatFilter) (N2684): core/src/mindustry/net/Administration.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Array = ["chatfilter_a"]
	var result: Dictionary = state.source_administration_add_chat_filter_state(base, "chatfilter_b")
	proof["add_chat_filter_appended"] = result.get("chat_filters", []) == ["chatfilter_a", "chatfilter_b"]
	proof["add_chat_filter_order_kept"] = result.get("chat_filters", [])[0] == "chatfilter_a"
	proof["add_chat_filter_input_unmutated"] = base.size() == 1
	proof["add_chat_filter_duplicate_kept"] = state.source_administration_add_chat_filter_state(base, "chatfilter_a").get("chat_filters", []).size() == 2
	var with_null: Dictionary = state.source_administration_add_chat_filter_state(base, null)
	proof["add_chat_filter_null_appended"] = with_null.get("chat_filters", []).size() == 2 and with_null.get("chat_filters", [])[1] == null
	proof["add_chat_filter_empty_list"] = state.source_administration_add_chat_filter_state([], "chatfilter_c").get("chat_filters", []) == ["chatfilter_c"]
	proof["add_chat_filter_size_grows"] = result.get("chat_filters", []).size() == 2
	proof["add_chat_filter_one_key_envelope"] = result.size() == 1 and result.has("chat_filters")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationAddChatFilterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.iconChar() (N2657):
	# Sector.java:175-178:
	# public String iconChar(){
	# if(info.contentIcon != null) return info.contentIcon.emoji();
	# if(info.icon != null) return (char)Iconc.codes.get(info.icon) + "";
	# return null;
	# }
	# Frame: the content-icon emoji precomputed
	# as content_emoji (nullable), the Iconc code
	# char as icon_char, gated by icon_present;
	# GD only picks between them in Java order.

	var result: Dictionary = state.source_sector_icon_char_state("★", true, "A")
	proof["icon_char_content_emoji"] = result.get("icon_char") == "★"
	proof["icon_char_icon_fallback"] = state.source_sector_icon_char_state(null, true, "A").get("icon_char") == "A"
	proof["icon_char_null"] = state.source_sector_icon_char_state(null, false, "A").get("icon_char") == null
	proof["icon_char_content_wins_over_icon"] = state.source_sector_icon_char_state("★", true, "A").get("icon_char") == "★"
	proof["icon_char_is_string_or_null"] = typeof(result.get("icon_char")) == TYPE_STRING and state.source_sector_icon_char_state(null, false, "A").get("icon_char") == null
	proof["icon_char_returns_one_key_envelope"] = result.size() == 1 and result.has("icon_char")
	var again: Dictionary = state.source_sector_icon_char_state("★", true, "A")
	proof["icon_char_deterministic"] = again == result
	var third: Dictionary = state.source_sector_icon_char_state("★", true, "A")
	proof["icon_char_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorIconCharProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

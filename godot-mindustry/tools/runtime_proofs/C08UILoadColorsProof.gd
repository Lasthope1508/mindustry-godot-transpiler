extends Node

const state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var accent: Color = Color.html("ffd37f")
	var stat: Color = Color.html("ffd37f")
	var neg: Color = Color.html("e55454")
	var c0: Dictionary = {"accent": Color.html("000000"), "other": Color.html("123456")}
	var r0: Dictionary = state.source_ui_load_colors_state(c0, accent, stat, neg)
	var out: Dictionary = r0.get("colors")
	proof["lc_put_order"] = r0.get("ops") == [["colors_put", "accent"], ["colors_put", "unlaunched"], ["colors_put", "highlight"], ["colors_put", "stat"], ["colors_put", "negstat"]]
	proof["lc_accent_and_stat"] = out.get("accent") == accent and out.get("stat") == stat
	proof["lc_unlaunched_hex"] = out.get("unlaunched") == Color.html("8982ed")
	proof["lc_highlight_lerp"] = out.get("highlight") == accent.lerp(Color.WHITE, 0.3) and accent == Color.html("ffd37f")
	proof["lc_negstat"] = out.get("negstat") == neg
	proof["lc_overwrites_existing"] = out.get("accent") != Color.html("000000")
	proof["lc_other_keys_kept"] = out.get("other") == Color.html("123456") and out.size() == 6
	proof["lc_input_not_mutated"] = c0.size() == 2 and c0.get("accent") == Color.html("000000")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UILoadColorsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

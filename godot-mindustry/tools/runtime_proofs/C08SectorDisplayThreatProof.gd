extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.displayThreat() (N2656):
	# Sector.java:79-84:
	# public String displayThreat(){
	# float step = 0.25f;
	# String color = Tmp.c1.set(Color.white).lerp(Color.scarlet, Mathf.round(threat, step)).toString();
	# String[] threats = {"low", "medium", "high", "extreme", "eradication"};
	# int index = Math.min((int)(threat / step), threats.length - 1);
	# return "[#" + color + "]" + Core.bundle.get("threat." + threats[index]);
	# }
	# Frame: the white-to-scarlet lerp precomputed as
	# lerped_color and the bundle lookup precomputed
	# as threat_text; GD only formats "[#" + color +
	# "]" + text. arc Color.toString() is 8 hex
	# digits RRGGBBAA, matched by to_html(true).

	var result: Dictionary = state.source_sector_display_threat_state(Color(1, 0, 0, 1), "Low")
	proof["display_threat_red_hex"] = result.get("display_threat") == "[#ff0000ff]Low"
	proof["display_threat_green_hex"] = state.source_sector_display_threat_state(Color(0, 1, 0, 1), "Medium").get("display_threat") == "[#00ff00ff]Medium"
	proof["display_threat_black_hex"] = state.source_sector_display_threat_state(Color(0, 0, 0, 1), "Extreme").get("display_threat") == "[#000000ff]Extreme"
	proof["display_threat_includes_text"] = result.get("display_threat").contains("Low")
	proof["display_threat_is_string"] = typeof(result.get("display_threat")) == TYPE_STRING
	proof["display_threat_returns_one_key_envelope"] = result.size() == 1 and result.has("display_threat")
	var again: Dictionary = state.source_sector_display_threat_state(Color(1, 0, 0, 1), "Low")
	proof["display_threat_deterministic"] = again == result
	var third: Dictionary = state.source_sector_display_threat_state(Color(1, 0, 0, 1), "Low")
	proof["display_threat_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorDisplayThreatProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

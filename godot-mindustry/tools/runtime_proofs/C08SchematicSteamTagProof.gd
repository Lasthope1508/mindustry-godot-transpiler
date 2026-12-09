extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematic.steamTag() (N2639):
# Schematic.steamTag() (core/src/mindustry/game/Schematic.java):
#     public String steamTag(){
#         return "schematic";
# Frame: A constant: no live lookup, GD returns the literal.

	proof['schematic_steam_tag_value'] = schematic_state.source_schematic_steam_tag_state().get("steam_tag") == "schematic"
	proof['schematic_steam_tag_is_string'] = typeof(schematic_state.source_schematic_steam_tag_state().get("steam_tag")) == TYPE_STRING
	proof['schematic_steam_tag_idempotent'] = schematic_state.source_schematic_steam_tag_state() == schematic_state.source_schematic_steam_tag_state()
	proof['schematic_steam_tag_returns_string'] = typeof(schematic_state.source_schematic_steam_tag_state().get("steam_tag")) == TYPE_STRING
	proof['schematic_steam_tag_result_has_key'] = schematic_state.source_schematic_steam_tag_state().has("steam_tag")
	proof['schematic_steam_tag_result_size_one'] = schematic_state.source_schematic_steam_tag_state().size() == 1
	proof['schematic_steam_tag_length'] = schematic_state.source_schematic_steam_tag_state().get("steam_tag").length() == 9
	proof['schematic_steam_tag_constant'] = schematic_state.source_schematic_steam_tag_state().get("steam_tag") == "schematic"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicSteamTagProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["unit_type_null_flying"] = state.source_content_parser_unit_type_state(null).get("provider") == "UnitEntity"
	proof["unit_type_mech_legs"] = state.source_content_parser_unit_type_state("mech").get("provider") == "MechUnit" and state.source_content_parser_unit_type_state("legs").get("provider") == "LegsUnit"
	proof["unit_type_naval_payload"] = state.source_content_parser_unit_type_state("naval").get("provider") == "UnitWaterMove" and state.source_content_parser_unit_type_state("payload").get("provider") == "PayloadUnit"
	proof["unit_type_missile_tank"] = state.source_content_parser_unit_type_state("missile").get("provider") == "TimedKillUnit" and state.source_content_parser_unit_type_state("tank").get("provider") == "TankUnit"
	proof["unit_type_hover_tether"] = state.source_content_parser_unit_type_state("hover").get("provider") == "ElevationMoveUnit" and state.source_content_parser_unit_type_state("tether").get("provider") == "BuildingTetherPayloadUnit"
	proof["unit_type_crawl"] = state.source_content_parser_unit_type_state("crawl").get("provider") == "CrawlUnit" and state.source_content_parser_unit_type_state("flying").get("provider") == "UnitEntity"
	var bad: Dictionary = state.source_content_parser_unit_type_state("bogus")
	proof["unit_type_invalid_throws"] = bad.get("throws") == true and bad.get("provider") == null
	proof["unit_type_invalid_message_exact"] = bad.get("error_message") == "Invalid unit type: 'bogus'. Must be 'flying/mech/legs/naval/payload/missile/tether/crawl'."
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserUnitTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

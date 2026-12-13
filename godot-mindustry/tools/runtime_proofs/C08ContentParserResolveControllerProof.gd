extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# ContentParser.resolveController(String) (N2759): the resolve(type, FlyingAI.class) result arrives as a precomputed class descriptor; GD delegates to the supply sibling of this same slot and returns its provider as the controller::get descriptor, with a resolve op pinning the FlyingAI default class. resolve() itself is not ported here.
	var inst: Dictionary = {"token": "ai"}
	var resolved: Dictionary = {"type_name": "GroundAI", "constructor_found": true, "instance": inst, "instance_throws": false}
	var r0: Dictionary = state.source_content_parser_resolve_controller_state("ground", resolved)
	proof["resolve_controller_provider_type"] = r0.get("controller").get("type_name") == "GroundAI"
	proof["resolve_controller_instance_identity"] = is_same(r0.get("controller").get("instance"), inst)
	proof["resolve_controller_resolve_op_first"] = r0.get("ops")[0] == ["resolve", "ground", "FlyingAI"]
	proof["resolve_controller_flying_ai_default"] = r0.get("ops")[0][2] == "FlyingAI"
	proof["resolve_controller_supply_op_second"] = r0.get("ops")[1] == ["get_declared_constructor", "GroundAI"] and r0.get("ops").size() == 2
	proof["resolve_controller_not_throws"] = r0.get("throws") == false
	var r1: Dictionary = state.source_content_parser_resolve_controller_state("ground", {"type_name": "GroundAI", "constructor_found": false, "instance": inst, "instance_throws": false})
	proof["resolve_controller_missing_constructor_throws"] = r1.get("throws") == true
	proof["resolve_controller_missing_controller_null"] = r1.get("controller") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserResolveControllerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

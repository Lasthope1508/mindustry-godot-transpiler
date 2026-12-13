extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# ContentParser.supply(Class<T>) (N2759): type_name plus constructor-found and the precomputed newInstance result; GD returns a provider descriptor binding type_name, instance identity and the lambda instance_throws flag. Unlike make, Java supply never calls setAccessible -- the ops list pins that absence. A throwing lambda does not make supply itself throw.
	var inst: Dictionary = {"token": "supplied"}
	var r0: Dictionary = state.source_content_parser_supply_state("FlyingAI", true, inst, false)
	proof["supply_provider_type"] = r0.get("provider").get("type_name") == "FlyingAI"
	proof["supply_instance_identity"] = is_same(r0.get("provider").get("instance"), inst)
	proof["supply_no_set_accessible"] = r0.get("ops") == [["get_declared_constructor", "FlyingAI"]]
	proof["supply_not_throws"] = r0.get("throws") == false
	var r1: Dictionary = state.source_content_parser_supply_state("FlyingAI", true, inst, true)
	proof["supply_lambda_throws_deferred"] = r1.get("throws") == false and r1.get("provider").get("instance_throws") == true
	var r2: Dictionary = state.source_content_parser_supply_state("FlyingAI", false, inst, false)
	proof["supply_missing_constructor_throws"] = r2.get("throws") == true
	proof["supply_missing_provider_null"] = r2.get("provider") == null
	proof["supply_missing_ops"] = r2.get("ops") == [["get_declared_constructor", "FlyingAI"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserSupplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematics.mapConfig(Block, int, int) (N2658):
	# Schematics.java:672-679:
	# private static Object mapConfig(Block block, int value, int position){
	# if(block instanceof Sorter || block instanceof Unloader || block instanceof ItemSource) return content.item(value);
	# if(block instanceof LiquidSource) return content.liquid(value);
	# if(block instanceof MassDriver || block instanceof ItemBridge) return Point2.unpack(value).sub(Point2.x(position), Point2.y(position));
	# if(block instanceof LightBlock) return value;
	# return null;
	# }
	# Frame: the frame hands the block kind plus the
	# resolved content names precomputed. Point2
	# pack(3, 4) is 196612, pack(1, 2) is 65538,
	# so the positive point is (2, 2); the
	# negative value -65531 unpacks to (-1, 5).

	var result: Dictionary = state.source_schematics_map_config_state("Sorter", 3, 0, "copper", null)
	proof["map_item_branch"] = result.get("config") == "copper" and state.source_schematics_map_config_state("Unloader", 3, 0, "lead", null).get("config") == "lead"
	proof["map_liquid_branch"] = state.source_schematics_map_config_state("LiquidSource", 2, 0, null, "water").get("config") == "water"
	proof["map_point_positive"] = state.source_schematics_map_config_state("MassDriver", 196612, 65538, null, null).get("config") == Vector2i(2, 2)
	proof["map_point_negative"] = state.source_schematics_map_config_state("ItemBridge", -65531, 0, null, null).get("config") == Vector2i(-1, 5)
	proof["map_light_branch"] = state.source_schematics_map_config_state("LightBlock", 7, 0, null, null).get("config") == 7
	proof["map_null_branch"] = state.source_schematics_map_config_state("Router", 3, 0, "copper", "water").get("config") == null
	proof["map_returns_one_key_envelope"] = result.size() == 1 and result.has("config")
	var again: Dictionary = state.source_schematics_map_config_state("Sorter", 3, 0, "copper", null)
	proof["map_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsMapConfigProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

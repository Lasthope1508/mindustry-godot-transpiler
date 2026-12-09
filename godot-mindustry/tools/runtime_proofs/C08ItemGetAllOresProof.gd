extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# Item.getAllOres() (N2645):
# Item.getAllOres() (Item.java:162-163):
#     public static Seq<Item> getAllOres(){
#         return content.blocks().select(b -> b instanceof OreBlock).map(b -> b.itemDrop);
#     }
# Frame: the block list arrives precomputed as {is_ore: bool, item_drop: String}
# dicts; GD does the select+map for real, in content.blocks() order.

	var blocks: Array = [{"is_ore": true, "item_drop": "copper"}, {"is_ore": false, "item_drop": "lead"}, {"is_ore": true, "item_drop": "titanium"}]
	proof['get_all_ores_value'] = registry_state.source_item_get_all_ores_state(blocks).get("ores") == ["copper", "titanium"]
	proof['get_all_ores_is_array'] = typeof(registry_state.source_item_get_all_ores_state(blocks).get("ores")) == TYPE_ARRAY
	proof['get_all_ores_idempotent'] = registry_state.source_item_get_all_ores_state(blocks) == registry_state.source_item_get_all_ores_state(blocks)
	proof['get_all_ores_returns_array'] = typeof(registry_state.source_item_get_all_ores_state(blocks).get("ores")) == TYPE_ARRAY
	proof['get_all_ores_result_has_key'] = registry_state.source_item_get_all_ores_state(blocks).has("ores")
	proof['get_all_ores_result_size_one'] = registry_state.source_item_get_all_ores_state(blocks).size() == 1
	proof['get_all_ores_empty'] = registry_state.source_item_get_all_ores_state([]).get("ores") == []
	proof['get_all_ores_preserves_order'] = registry_state.source_item_get_all_ores_state(blocks).get("ores")[0] == "copper" and registry_state.source_item_get_all_ores_state(blocks).get("ores")[1] == "titanium"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemGetAllOresProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

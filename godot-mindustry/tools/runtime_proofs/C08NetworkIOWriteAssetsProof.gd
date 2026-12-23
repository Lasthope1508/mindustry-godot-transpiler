extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var assets: Array = [{"path": "a.png", "bytes": [1, 2, 3]}, {"path": "b.ogg", "bytes": [9, 8]}]
	var r0 := state.source_network_io_write_assets_state(assets, -1)
	proof["ops_order"] = r0.get("ops") == [["write_int", 2], ["write_int", 3], ["write", [1, 2, 3]], ["write_int", 2], ["write", [9, 8]]] and r0.get("written") == 2 and r0.get("error") == null
	proof["empty_writes_zero"] = state.source_network_io_write_assets_state([], -1).get("ops") == [["write_int", 0]]
	var rm := state.source_network_io_write_assets_state([assets[0], {"path": "missing.bin", "bytes": null}, assets[1]], -1)
	proof["missing_cache_throws_with_path"] = rm.get("error") == "RuntimeException: Cache file for asset missing.bin not found!" and rm.get("written") == 1 and rm.get("ops").size() == 3
	proof["zero_length_asset_writes"] = state.source_network_io_write_assets_state([{"path": "z", "bytes": []}], -1).get("ops") == [["write_int", 1], ["write_int", 0], ["write", []]]
	var rn := state.source_network_io_write_assets_state([assets[0], null], -1)
	proof["null_asset_npe_partial"] = rn.get("error") == "NullPointerException" and rn.get("written") == 1
	var rnull := state.source_network_io_write_assets_state(null, -1)
	proof["null_assets_npe_no_write"] = rnull.get("ops") == [] and rnull.get("error") == "NullPointerException"
	var rt := state.source_network_io_write_assets_state(assets, 1)
	proof["io_throw_wraps_runtime"] = rt.get("error") == "RuntimeException" and rt.get("written") == 0 and rt.get("ops").size() == 3
	proof["length_prefix_per_asset"] = state.source_network_io_write_assets_state([assets[1], assets[0]], -1).get("ops")[1] == ["write_int", 2]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_WRITE_ASSETS_PROOF " + JSON.stringify(proof))
	get_tree().quit()

extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var h1: Array = []
	for i in 32: h1.append(i)
	var h2: Array = []
	for i in 32: h2.append(255 - i)
	var assets: Array = [{"path": "a.png", "byte_hash": h1}, {"path": "b.ogg", "byte_hash": h2}]
	var r0 := state.source_network_io_write_required_assets_state(assets, -1)
	proof["ops_order"] = r0.get("ops") == [["write_int", 2], ["write", h1], ["write", h2]] and r0.get("written") == 2 and r0.get("error") == null
	proof["empty_writes_zero"] = state.source_network_io_write_required_assets_state([], -1).get("ops") == [["write_int", 0]]
	var rm := state.source_network_io_write_required_assets_state([{"path": "a.png", "byte_hash": h1}, {"path": "missing.bin", "byte_hash": null}, {"path": "c.png", "byte_hash": h2}], -1)
	proof["missing_hash_throws_with_path"] = rm.get("error") == "RuntimeException: Invalid asset (missing hash): missing.bin" and rm.get("ops") == [["write_int", 3], ["write", h1]] and rm.get("written") == 1
	proof["short_hash_written_verbatim"] = state.source_network_io_write_required_assets_state([{"path": "s", "byte_hash": [1, 2, 3]}], -1).get("ops") == [["write_int", 1], ["write", [1, 2, 3]]]
	var rn := state.source_network_io_write_required_assets_state([{"path": "a.png", "byte_hash": h1}, null], -1)
	proof["null_asset_npe_partial"] = rn.get("error") == "NullPointerException" and rn.get("written") == 1
	proof["null_assets_npe_no_write"] = state.source_network_io_write_required_assets_state(null, -1).get("ops") == [] and state.source_network_io_write_required_assets_state(null, -1).get("error") == "NullPointerException"
	var rt := state.source_network_io_write_required_assets_state(assets, 1)
	proof["io_throw_wraps_runtime"] = rt.get("error") == "RuntimeException" and rt.get("ops").size() == 2 and rt.get("written") == 0
	proof["index_order_preserved"] = state.source_network_io_write_required_assets_state([assets[1], assets[0]], -1).get("ops")[1] == ["write", h2]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_WRITE_REQUIRED_ASSETS_PROOF " + JSON.stringify(proof))
	get_tree().quit()

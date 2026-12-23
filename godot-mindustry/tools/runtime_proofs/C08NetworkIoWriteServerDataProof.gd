extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _w(headless, server_name, player_name, desc, map_name, tp_setting, player_count, wave, build, vtype, mode, limit, mode_name, port_setting, default_port) -> Dictionary:
	return state.source_network_io_write_server_data_state(headless, server_name, player_name, desc, map_name, tp_setting, player_count, wave, build, vtype, mode, limit, mode_name, port_setting, default_port)


func _base() -> Dictionary:
	return _w(true, "srv", "bob", "hello", "map1", 7, 5, 3, 146, "official", 1, 10, "custom", 6567, 6567)


func _ready() -> void:
	var proof: Dictionary = {}
	var base := _base()
	proof["headless_name_desc_selected"] = base.get("name") == "srv" and base.get("description") == "hello" and base.get("error") == null
	var client := _w(false, "srv", "bob", "hello", "map1", 7, 5, 3, 146, "official", 1, 10, "custom", 6567, 6567)
	var client_null_desc := _w(false, "srv", "bob", null, "map1", 7, 5, 3, 146, "official", 1, 10, "custom", 6567, 6567)
	proof["client_name_desc_empty"] = client.get("name") == "bob" and client.get("description") == "" and client_null_desc.get("error") == null
	var off := _w(true, "srv", "bob", "off", "map1", 7, 5, 3, 146, "official", 1, 10, "custom", 6567, 6567)
	proof["desc_off_empty"] = off.get("description") == ""
	var fallback := _w(true, "srv", "bob", "hello", "map1", null, 5, 3, 146, "official", 1, 10, "custom", null, 6567)
	var fb: PackedByteArray = fallback.get("bytes")
	var bb: PackedByteArray = base.get("bytes")
	proof["settings_fallbacks"] = fb.slice(9, 13) == PackedByteArray([0, 0, 0, 5]) and fb.slice(fb.size() - 2) == PackedByteArray([0x19, 0xa7]) and bb.slice(9, 13) == PackedByteArray([0, 0, 0, 7])
	var expected := PackedByteArray()
	expected.append_array(PackedByteArray([3]))
	expected.append_array("srv".to_utf8_buffer())
	expected.append_array(PackedByteArray([4]))
	expected.append_array("map1".to_utf8_buffer())
	expected.append_array(PackedByteArray([0, 0, 0, 7, 0, 0, 0, 3, 0, 0, 0, 146]))
	expected.append_array(PackedByteArray([8]))
	expected.append_array("official".to_utf8_buffer())
	expected.append_array(PackedByteArray([1, 0, 0, 0, 10]))
	expected.append_array(PackedByteArray([5]))
	expected.append_array("hello".to_utf8_buffer())
	expected.append_array(PackedByteArray([6]))
	expected.append_array("custom".to_utf8_buffer())
	expected.append_array(PackedByteArray([0x19, 0xa7]))
	proof["byte_layout_exact"] = bb == expected and base.get("capacity") == 500 and base.get("position") == expected.size()
	var trunc := _w(true, "a".repeat(101), "bob", "d".repeat(101), "m".repeat(65), 7, 5, 3, 146, "v".repeat(33), 1, 10, "n".repeat(51), 6567, 6567)
	proof["truncation_maxlens"] = trunc.get("position") == 370 and trunc.get("bytes")[0] == 100 and trunc.get("bytes")[101] == 64
	var wrap := _w(true, "", "bob", "", "", 0, 0, 0, 0, "", 200, 0, "", 40000, 6567)
	var wb: PackedByteArray = wrap.get("bytes")
	var neg_port := _w(true, "", "bob", "", "", 0, 0, 0, 0, "", 0, 0, "", -1, 6567)
	var nb: PackedByteArray = neg_port.get("bytes")
	proof["mode_byte_and_port_short_wrap"] = wb[15] == 200 and wb[22] == 0x9c and wb[23] == 0x40 and nb[22] == 0xff and nb[23] == 0xff
	var desc_null := _w(true, "srv", "bob", null, "map1", 7, 5, 3, 146, "official", 1, 10, "custom", 6567, 6567)
	var name_null := _w(true, null, "bob", "hello", "map1", 7, 5, 3, 146, "official", 1, 10, "custom", 6567, 6567)
	var map_null := _w(true, "srv", "bob", "hello", null, 7, 5, 3, 146, "official", 1, 10, "custom", 6567, 6567)
	var vtype_null := _w(true, "srv", "bob", "hello", "map1", 7, 5, 3, 146, null, 1, 10, "custom", 6567, 6567)
	var mode_name_null := _w(true, "srv", "bob", "hello", "map1", 7, 5, 3, 146, "official", 1, 10, null, 6567, 6567)
	proof["null_legs_throw"] = desc_null.get("error") == "NullPointerException" and desc_null.get("stage") == "description" and desc_null.get("position") == 0 and name_null.get("stage") == "name" and map_null.get("stage") == "map" and map_null.get("position") == 4 and vtype_null.get("stage") == "version_type" and mode_name_null.get("error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_WRITE_SERVER_DATA_PROOF " + JSON.stringify(proof))
	get_tree().quit()

extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _s(buf: PackedByteArray, s: String) -> void:
	var b := s.to_utf8_buffer()
	buf.append(b.size() & 0xff)
	buf.append_array(b)


func _i(buf: PackedByteArray, v: int) -> void:
	buf.append((v >> 24) & 0xff)
	buf.append((v >> 16) & 0xff)
	buf.append((v >> 8) & 0xff)
	buf.append(v & 0xff)


func _buf(host: String, mode: int, port: int, mode_name: String) -> PackedByteArray:
	var buf := PackedByteArray()
	_s(buf, host)
	_s(buf, "map1")
	_i(buf, 7)
	_i(buf, 3)
	_i(buf, 146)
	_s(buf, "official")
	buf.append(mode & 0xff)
	_i(buf, 10)
	_s(buf, "hello")
	_s(buf, mode_name)
	buf.append((port >> 8) & 0xff)
	buf.append(port & 0xff)
	return buf


func _ready() -> void:
	var proof: Dictionary = {}
	var modes := ["survival", "sandbox", "attack"]
	var base_buf := _buf("srv", 1, 6567, "custom")
	var base := state.source_network_io_read_server_data_state(42, "1.2.3.4", base_buf, 6567, modes)
	var host: Dictionary = base.get("host")
	proof["roundtrip_fields"] = base.get("error") == null and host.get("ping") == 42 and host.get("name") == "srv" and host.get("address") == "1.2.3.4" and host.get("port") == 6567 and host.get("map") == "map1" and host.get("wave") == 3 and host.get("players") == 7 and host.get("version") == 146 and host.get("version_type") == "official" and host.get("gamemode") == "sandbox" and host.get("gamemode_index") == 1 and host.get("player_limit") == 10 and host.get("description") == "hello" and host.get("mode_name") == "custom" and base.get("position") == base_buf.size()
	var clamp := state.source_network_io_read_server_data_state(0, "h", _buf("srv", 99, 6567, "custom"), 6567, modes)
	proof["mode_clamp_high"] = clamp.get("error") == null and clamp.get("mode") == 99 and clamp.get("host").get("gamemode_index") == 0 and clamp.get("host").get("gamemode") == "survival"
	var neg := state.source_network_io_read_server_data_state(0, "h", _buf("srv", 255, 6567, "custom"), 6567, modes)
	proof["mode_negative_throws"] = neg.get("error") == "ArrayIndexOutOfBoundsException" and neg.get("stage") == "gamemode" and neg.get("mode") == -1 and neg.get("host") == null
	var zero_port := state.source_network_io_read_server_data_state(0, "h", _buf("srv", 1, 0, "custom"), 7777, modes)
	proof["port_zero_fallback_vars"] = zero_port.get("host").get("port") == 7777
	var neg_port := state.source_network_io_read_server_data_state(0, "h", _buf("srv", 1, 0xffff, "custom"), 7777, modes)
	proof["port_negative_kept"] = neg_port.get("host").get("port") == -1
	var empty_mode_name := state.source_network_io_read_server_data_state(0, "h", _buf("srv", 1, 6567, ""), 6567, modes)
	proof["mode_name_empty_null"] = empty_mode_name.get("host").get("mode_name") == null and host.get("mode_name") == "custom"
	var empty_buf := state.source_network_io_read_server_data_state(0, "h", PackedByteArray(), 6567, modes)
	var trunc_int := state.source_network_io_read_server_data_state(0, "h", base_buf.slice(0, 11), 6567, modes)
	var trunc_str := state.source_network_io_read_server_data_state(0, "h", PackedByteArray([10, 65]), 6567, modes)
	var null_buf := state.source_network_io_read_server_data_state(0, "h", null, 6567, modes)
	proof["underflow_throws"] = empty_buf.get("error") == "BufferUnderflowException" and empty_buf.get("stage") == "host" and trunc_int.get("error") == "BufferUnderflowException" and trunc_int.get("stage") == "players" and trunc_str.get("stage") == "host" and null_buf.get("error") == "NullPointerException"
	var long_host := state.source_network_io_read_server_data_state(0, "h", _buf("a".repeat(200), 2, 6567, "custom"), 6567, modes)
	proof["length_unsigned_byte"] = long_host.get("error") == null and long_host.get("host").get("name").length() == 200 and long_host.get("host").get("map") == "map1" and long_host.get("host").get("gamemode") == "attack"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_READ_SERVER_DATA_PROOF " + JSON.stringify(proof))
	get_tree().quit()

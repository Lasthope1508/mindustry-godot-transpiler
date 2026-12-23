extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ok := state.source_net_connect_state("127.0.0.1", 6567, "cb", false, false)
	var already := state.source_net_connect_state("127.0.0.1", 6567, "cb", true, false)
	var thrown := state.source_net_connect_state("127.0.0.1", 6567, "cb", false, true)
	proof["clear_first"] = ok.get("ops")[0] == ["streams_clear"] and ok.get("ops")[1] == ["current_stream_null"] and already.get("ops")[0] == ["streams_clear"]
	proof["event_before_provider"] = ok.get("ops")[2] == ["fire_client_server_connect_event", "127.0.0.1", 6567] and ok.get("ops")[3] == ["provider_connect_client", "127.0.0.1", 6567, "cb"]
	proof["success_fields"] = ok.get("active") == true and ok.get("server") == false
	proof["already_active_show_error"] = already.get("error") == "alreadyconnected" and already.get("ops")[2] == ["show_error", "alreadyconnected"]
	proof["already_active_no_provider"] = already.get("ops").size() == 3 and already.get("active") == true and already.get("server") == null
	proof["provider_throw_show_error"] = thrown.get("error") == "io_exception" and thrown.get("ops")[4] == ["show_error", "io_exception"]
	proof["provider_throw_fields_untouched"] = thrown.get("active") == false and thrown.get("server") == null
	proof["error_null_on_success"] = ok.get("error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_CONNECT_PROOF " + JSON.stringify(proof))
	get_tree().quit()

extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetServer.checkColor(String) (N2669):
	# NetServer.java:1169-1192:
	# public String checkColor(String str){
	# for(int i = 1; i < str.length(); i++){
	# if(str.charAt(i) == ']'){
	# String color = str.substring(1, i);
	# if(Colors.get(color.toUpperCase()) != null
	# || Colors.get(color.toLowerCase()) != null){
	# Color result = (Colors.get(color.toLowerCase())
	# == null ? Colors.get(color.toUpperCase())
	# : Colors.get(color.toLowerCase()));
	# if(result.a < 1f){
	# return str.substring(i + 1);
	# } }else{ try{
	# Color result = Color.valueOf(color);
	# if(result.a < 1f){
	# return str.substring(i + 1);
	# } }catch(Exception e){
	# return str; } } } }
	# return str; }
	# Frame: precomputed Colors name -> alpha map
	# (colors) in, stripped string out.

	var colors: Dictionary = {"CLEAR": 0.0, "RED": 1.0}
	var stripped: Dictionary = state.source_net_server_check_color_state("[clear]Hello", colors)
	proof["check_color_named_transparent_stripped"] = stripped.get("result") == "Hello"
	var kept: Dictionary = state.source_net_server_check_color_state("[red]Hello", colors)
	proof["check_color_named_opaque_kept"] = kept.get("result") == "[red]Hello"
	var hex_stripped: Dictionary = state.source_net_server_check_color_state("[ff000080]Hello", colors)
	proof["check_color_hex_transparent_stripped"] = hex_stripped.get("result") == "Hello"
	var hex_kept: Dictionary = state.source_net_server_check_color_state("[ff0000]Hello", colors)
	proof["check_color_hex_opaque_kept"] = hex_kept.get("result") == "[ff0000]Hello"
	var short_hex: Dictionary = state.source_net_server_check_color_state("[zz]Hello", colors)
	proof["check_color_short_hex_returns_input"] = short_hex.get("result") == "[zz]Hello"
	var mixed: Dictionary = {"red": 0.0, "RED": 1.0}
	var lower_first: Dictionary = state.source_net_server_check_color_state("[red]Hello", mixed)
	proof["check_color_lowercase_name_preferred"] = lower_first.get("result") == "Hello"
	var no_close: Dictionary = state.source_net_server_check_color_state("[redHello", colors)
	proof["check_color_no_closing_bracket_kept"] = no_close.get("result") == "[redHello"
	var again: Dictionary = state.source_net_server_check_color_state("[clear]Hello", colors)
	proof["check_color_deterministic"] = again == stripped

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerCheckColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

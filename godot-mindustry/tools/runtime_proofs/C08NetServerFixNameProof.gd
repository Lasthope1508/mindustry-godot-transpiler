extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetServer.fixName(String) (N2669):
	# NetServer.java:1145-1166:
	# public String fixName(String name){
	# name = name.trim().replace("\n", "")
	# .replace("\t", "");
	# if(name.equals("[") || name.equals("]")){
	# return ""; }
	# for(int i = 0; i < name.length(); i++){
	# if(name.charAt(i) == '[' && i != name.length() - 1
	# && name.charAt(i + 1) != '[' && (i == 0
	# || name.charAt(i - 1) != '[')){
	# String prev = name.substring(0, i);
	# String next = name.substring(i);
	# String result = checkColor(next);
	# name = prev + result; } }
	# StringBuilder result = new StringBuilder();
	# int curChar = 0;
	# while(curChar < name.length()
	# && result.toString().getBytes(Strings.utf8).length
	# < maxNameLength){
	# result.append(name.charAt(curChar++)); }
	# return result.toString(); }
	# Frame: precomputed Colors name -> alpha map
	# (colors) + maxNameLength (40) in, cleaned
	# name out. The bracket loop calls the sibling
	# checkColor of this same slice.

	var colors: Dictionary = {"CLEAR": 0.0, "RED": 1.0}
	var stripped: Dictionary = state.source_net_server_fix_name_state("[clear]Bob", colors, 40)
	proof["fix_name_strips_transparent_tag"] = stripped.get("result") == "Bob"
	var kept: Dictionary = state.source_net_server_fix_name_state("[red]Bob", colors, 40)
	proof["fix_name_keeps_opaque_tag"] = kept.get("result") == "[red]Bob"
	var escaped: Dictionary = state.source_net_server_fix_name_state("[[red]Bob", colors, 40)
	proof["fix_name_double_bracket_escape"] = escaped.get("result") == "[[red]Bob"
	var lone_open: Dictionary = state.source_net_server_fix_name_state("[", colors, 40)
	var lone_close: Dictionary = state.source_net_server_fix_name_state("]", colors, 40)
	proof["fix_name_lone_bracket_returns_empty"] = lone_open.get("result") == "" and lone_close.get("result") == ""
	var trimmed: Dictionary = state.source_net_server_fix_name_state("  \nBob\t ", colors, 40)
	proof["fix_name_trims_and_strips_tabs"] = trimmed.get("result") == "Bob"
	var long_name: String = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
	var truncated: Dictionary = state.source_net_server_fix_name_state(long_name, colors, 40)
	proof["fix_name_truncates_to_max_name_length"] = truncated.get("result") == "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
	proof["fix_name_returns_one_key_envelope"] = stripped.size() == 1 and stripped.has("result")
	var again: Dictionary = state.source_net_server_fix_name_state("[clear]Bob", colors, 40)
	proof["fix_name_deterministic"] = again == stripped

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerFixNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

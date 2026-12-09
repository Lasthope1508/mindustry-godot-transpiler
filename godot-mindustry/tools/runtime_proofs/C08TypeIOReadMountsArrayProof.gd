extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readMounts(Reads, WeaponMount[]) (N2654):
	# TypeIO.java:288-304:
	# public static WeaponMount[] readMounts(Reads read, WeaponMount[] mounts){
	# byte len = read.b();
	# for(int i = 0; i < len; i++){
	# byte state = read.b();
	# float ax = read.f(), ay = read.f();
	# if(i <= mounts.length - 1){
	# WeaponMount m = mounts[i];
	# m.aimX = ax;
	# m.aimY = ay;
	# m.shoot = (state & 1) != 0;
	# m.rotate = (state & 2) != 0;
	# }
	# }
	# return mounts;
	# }
	# Frame: the GD function receives the
	# already-read byte length, the precomputed
	# mount array and the already-read per-entry
	# (state, aimX, aimY) values as "entries"
	# dicts. Only entries whose index fits the
	# array update a mount; extra entries are
	# consumed by the frame and ignored.

	var mounts: Array = [{"aim_x": 0.0, "aim_y": 0.0, "shoot": false, "rotate": false}]
	var entries: Array = [{"state": 3, "aim_x": 1.5, "aim_y": -2.5}]
	var result: Dictionary = state.source_type_io_read_mounts_array_state(1, mounts, entries)
	proof["mounts_updates_aim"] = result.get("mounts")[0].get("aim_x") == 1.5 and result.get("mounts")[0].get("aim_y") == -2.5
	proof["mounts_state_bits_set_flags"] = result.get("mounts")[0].get("shoot") == true and result.get("mounts")[0].get("rotate") == true
	var extra: Dictionary = state.source_type_io_read_mounts_array_state(2, [{"aim_x": 0.0, "aim_y": 0.0, "shoot": false, "rotate": false}], [{"state": 1, "aim_x": 7.0, "aim_y": 8.0}, {"state": 2, "aim_x": 9.0, "aim_y": 10.0}])
	proof["mounts_extra_entries_ignored"] = extra.get("mounts").size() == 1 and extra.get("mounts")[0].get("aim_x") == 7.0 and extra.get("mounts")[0].get("shoot") == true and extra.get("mounts")[0].get("rotate") == false
	proof["mounts_empty_is_empty"] = state.source_type_io_read_mounts_array_state(0, [], []).get("mounts") == []
	proof["mounts_returns_one_key_envelope"] = result.size() == 1 and result.has("mounts")
	proof["mounts_result_has_mounts_key"] = result.has("mounts")
	var again: Dictionary = state.source_type_io_read_mounts_array_state(1, mounts, entries)
	proof["mounts_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_mounts_array_state(1, mounts, entries)
	proof["mounts_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadMountsArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

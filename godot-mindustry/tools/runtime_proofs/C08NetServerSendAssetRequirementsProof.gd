extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player := {"token": "p"}
	var assets: Array = [{"name": "a"}, {"name": "b"}]
	var r: Dictionary = state.source_net_server_send_asset_requirements_state(player, assets)
	var inner: Array = r.get("ops")[0][1]
	proof["submit_op"] = r.get("ops")[0][0] == "submit"
	proof["write_inside_submit"] = inner[0] == ["write_required_assets", assets]
	proof["send_async_inside_submit"] = inner[1][0] == "send_stream_async"
	proof["lambda_order"] = inner.size() == 2 and inner[0][0] == "write_required_assets" and inner[1][0] == "send_stream_async"
	proof["stream_kind"] = inner[1][1] == "asset_requirement_stream"
	proof["assets_identity"] = is_same(r.get("assets"), assets) and is_same(inner[0][1], assets)
	proof["player_identity"] = is_same(r.get("player"), player)
	proof["single_op"] = r.get("ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerSendAssetRequirementsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))

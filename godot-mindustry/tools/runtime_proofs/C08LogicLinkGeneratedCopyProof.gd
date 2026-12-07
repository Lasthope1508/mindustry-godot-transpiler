# UNEXECUTED source-derived RED proof draft; no allocation or result claim.
extends Node
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

func _bits(value: float) -> PackedByteArray:
	var bytes := PackedByteArray()
	bytes.resize(8)
	bytes.encode_double(0, value)
	return bytes

func _snapshot(receiver: Variant) -> Dictionary:
	return {"x": receiver.x, "y": receiver.y, "name": receiver.name, "valid": receiver.valid, "lastBuild": receiver.lastBuild, "logicVar": receiver.logicVar}

func _retained_unchanged(receivers: Array, snapshots: Array) -> bool:
	if receivers.size() != snapshots.size():
		return false
	for index in range(receivers.size()):
		var receiver: Variant = receivers[index]
		var before: Dictionary = snapshots[index]
		if receiver.x != before["x"] or receiver.y != before["y"] or receiver.name != before["name"] or receiver.valid != before["valid"] or not is_same(receiver.lastBuild, before["lastBuild"]) or not is_same(receiver.logicVar, before["logicVar"]):
			return false
	return true

func _finish(proof: Dictionary, identity: String) -> void:
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof(identity, proof)
	if DisplayServer.get_name() == "headless":
		get_tree().quit(proof_state.exit_code(proof))

func _ready() -> void:
	var proof: Dictionary = {"resource_present": false, "source_nested_identity": false, "required_constructor_abi": false, "constructor_assignment": false, "fresh_caches": false, "copy_abi": false, "distinct_copy": false, "copied_fields": false, "copy_fresh_caches": false, "source_unchanged": false, "mutation_independent": false, "copies_independent": false, "current_fields_observed": false, "null_name": false, "unicode_name": false, "int32_extremes": false, "derived_returns_lexical_base": false, "no_outer_resource_dependency": false, "inspection_source_valid_arguments": false, "registry_qualified_lookup": false}
	var path: String = "res://src/generated/classes/mindustry/world/blocks/logic/LogicBlock/LogicLink.gd"
	proof["resource_present"] = ResourceLoader.exists(path)
	if not proof["resource_present"]:
		_finish(proof, "C08LogicLinkGeneratedCopyProof")
		return
	var script: Variant = load(path)
	var constants: Dictionary = script.get_script_constant_map()
	proof["source_nested_identity"] = constants.get("JAVA_QUALIFIED_NAME") == "mindustry.world.blocks.logic.LogicBlock.LogicLink" and constants.get("JAVA_ENCLOSING_TYPE") == "mindustry.world.blocks.logic.LogicBlock"
	for method in script.get_script_method_list():
		if method["name"] == "_init":
			proof["required_constructor_abi"] = method["args"].map(func(arg): return str(arg["name"])) == ["x", "y", "name", "valid"] and method["args"].map(func(arg): return arg["type"]) == [TYPE_INT, TYPE_INT, TYPE_NIL, TYPE_BOOL] and method["default_args"].is_empty()
	var runtime: Variant = load("res://src/game/SourceGeneratedClassRuntime.gd")
	var inspected: Variant = runtime._new_inspection_instance(script)
	proof["inspection_source_valid_arguments"] = inspected != null and inspected.get_script() == script and inspected.x == 0 and inspected.y == 0 and inspected.name == null and inspected.valid == false and inspected.lastBuild == null and inspected.logicVar == null
	var registry: Variant = load("res://src/generated/GeneratedClassRegistry.gd")
	var entry: Dictionary = registry.find_by_java_name("LogicBlock.LogicLink")
	proof["registry_qualified_lookup"] = entry.get("gdscript_path") == path and entry.get("java_static_nested") == true and entry.get("java_leaf_name") == "LogicLink" and runtime.java_key_for_entry(entry) == "mindustry.world.blocks.logic.LogicBlock.LogicLink"
	var receiver: Variant = script.new(-7, 11, "link", true)
	proof["constructor_assignment"] = receiver.x == -7 and receiver.y == 11 and receiver.name == "link" and receiver.valid == true
	proof["fresh_caches"] = receiver.lastBuild == null and receiver.logicVar == null
	proof["copy_abi"] = false
	for method in script.get_script_method_list():
		if method["name"] == "java_method_copy_1":
			proof["copy_abi"] = method["args"].size() == 1 and method["args"][0]["name"] == "_args" and method["args"][0]["type"] == TYPE_ARRAY and method["default_args"].size() == 1 and "func java_method_copy_1(_args: Array = []) -> Variant:" in script.source_code and method["return"]["type"] == TYPE_NIL and (method["return"].get("usage", 0) & PROPERTY_USAGE_NIL_IS_VARIANT) != 0
	if not proof["copy_abi"]:
		_finish(proof, "C08LogicLinkGeneratedCopyProof")
		return
	# Opaque references only; this does not construct live Building/LVar state.
	var building: Variant = RefCounted.new()
	var variable: Variant = RefCounted.new()
	receiver.lastBuild = building
	receiver.logicVar = variable
	var copied: Variant = receiver.java_method_copy_1()
	proof["distinct_copy"] = not is_same(copied, receiver) and copied.get_script() == script
	proof["copied_fields"] = copied.x == -7 and copied.y == 11 and copied.name == "link" and copied.valid == true
	proof["copy_fresh_caches"] = copied.lastBuild == null and copied.logicVar == null
	proof["source_unchanged"] = receiver.x == -7 and receiver.y == 11 and receiver.name == "link" and receiver.valid == true and is_same(receiver.lastBuild, building) and is_same(receiver.logicVar, variable)
	copied.x = 100
	copied.name = "copy only"
	proof["mutation_independent"] = receiver.x == -7 and receiver.name == "link"
	var retained: Array = [copied]
	var retained_snapshots: Array = [_snapshot(copied)]
	var another: Variant = receiver.java_method_copy_1()
	proof["copies_independent"] = not is_same(another, copied) and not is_same(another, receiver) and another.get_script() == script and another.x == -7 and another.y == 11 and another.name == "link" and another.valid == true
	proof["copy_fresh_caches"] = proof["copy_fresh_caches"] and another.lastBuild == null and another.logicVar == null
	proof["source_unchanged"] = proof["source_unchanged"] and receiver.x == -7 and receiver.y == 11 and receiver.name == "link" and receiver.valid == true and is_same(receiver.lastBuild, building) and is_same(receiver.logicVar, variable)
	proof["copies_independent"] = proof["copies_independent"] and _retained_unchanged(retained, retained_snapshots)
	retained.append(another)
	retained_snapshots.append(_snapshot(another))
	receiver.x = -2147483648
	receiver.y = 2147483647
	receiver.name = null
	receiver.valid = false
	copied = receiver.java_method_copy_1()
	proof["current_fields_observed"] = copied.x == receiver.x and copied.y == receiver.y and copied.valid == false
	proof["null_name"] = copied.name == null
	proof["int32_extremes"] = copied.x == -2147483648 and copied.y == 2147483647
	proof["copies_independent"] = proof["copies_independent"] and not is_same(copied, receiver) and copied.get_script() == script and retained.all(func(previous): return not is_same(previous, copied))
	proof["copy_fresh_caches"] = proof["copy_fresh_caches"] and copied.lastBuild == null and copied.logicVar == null
	proof["source_unchanged"] = proof["source_unchanged"] and receiver.x == -2147483648 and receiver.y == 2147483647 and receiver.name == null and receiver.valid == false and is_same(receiver.lastBuild, building) and is_same(receiver.logicVar, variable)
	proof["copies_independent"] = proof["copies_independent"] and _retained_unchanged(retained, retained_snapshots)
	retained.append(copied)
	retained_snapshots.append(_snapshot(copied))
	receiver.name = "liên kết Ω 😀"
	var unicode_copy: Variant = receiver.java_method_copy_1()
	proof["unicode_name"] = unicode_copy.name == "liên kết Ω 😀" and unicode_copy.x == -2147483648 and unicode_copy.y == 2147483647 and unicode_copy.valid == false
	proof["copies_independent"] = proof["copies_independent"] and not is_same(unicode_copy, receiver) and unicode_copy.get_script() == script and retained.all(func(previous): return not is_same(previous, unicode_copy))
	proof["copy_fresh_caches"] = proof["copy_fresh_caches"] and unicode_copy.lastBuild == null and unicode_copy.logicVar == null
	proof["source_unchanged"] = proof["source_unchanged"] and receiver.x == -2147483648 and receiver.y == 2147483647 and receiver.name == "liên kết Ω 😀" and receiver.valid == false and is_same(receiver.lastBuild, building) and is_same(receiver.logicVar, variable)
	proof["copies_independent"] = proof["copies_independent"] and _retained_unchanged(retained, retained_snapshots)
	retained.append(unicode_copy)
	retained_snapshots.append(_snapshot(unicode_copy))
	var derived_script: Variant = load("res://tools/runtime_proofs/C08LogicLinkCopyDerivedFixture.gd")
	var derived: Variant = derived_script.new(3, 5, "derived", false)
	derived.lastBuild = building
	derived.logicVar = variable
	var base_copy: Variant = derived.java_method_copy_1()
	proof["derived_returns_lexical_base"] = derived.get_script() == derived_script and base_copy.get_script() == script and not is_same(base_copy, derived) and base_copy.x == 3 and base_copy.y == 5 and base_copy.name == "derived" and base_copy.valid == false
	proof["copies_independent"] = proof["copies_independent"] and retained.all(func(previous): return not is_same(previous, base_copy))
	proof["copies_independent"] = proof["copies_independent"] and _retained_unchanged(retained, retained_snapshots)
	proof["copy_fresh_caches"] = proof["copy_fresh_caches"] and base_copy.lastBuild == null and base_copy.logicVar == null
	proof["source_unchanged"] = proof["source_unchanged"] and derived.x == 3 and derived.y == 5 and derived.name == "derived" and derived.valid == false and is_same(derived.lastBuild, building) and is_same(derived.logicVar, variable)
	proof["no_outer_resource_dependency"] = true
	for dependency in ResourceLoader.get_dependencies(path):
		if "res://src/generated/classes/mindustry/world/blocks/logic/LogicBlock.gd" in str(dependency):
			proof["no_outer_resource_dependency"] = false
	_finish(proof, "C08LogicLinkGeneratedCopyProof")

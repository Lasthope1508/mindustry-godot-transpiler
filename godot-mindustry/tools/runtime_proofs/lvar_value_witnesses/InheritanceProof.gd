# Witness ABI only: no gameplay, source-class or source-method acceptance.
extends SceneTree

const Dispatch = preload("res://src/runtime/LVarValueDispatch.gd")
const WitnessCohort = preload("res://tools/runtime_proofs/lvar_value_witnesses/Cohort.gd")
const ParentRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/Parent.gd")
const GrandchildRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/Grandchild.gd")
const NoOverrideRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/NoOverride.gd")
const ObjOnlyRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/ObjOnly.gd")
const MalformedRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/Malformed.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const NUM := "mindustry.logic.LVar.num()"
const OBJ := "mindustry.logic.LVar.obj()"

class UnknownGrandchild:
	extends "res://tools/runtime_proofs/lvar_value_witnesses/Grandchild.gd"
	func java_method_num_4(_args: Array = []) -> float:
		events.append("unknown_legacy")
		return 0.0

class Callers:
	extends RefCounted
	var events: Array = []
	var leaf_result: Variant
	var middle_result: Variant
	func middle(receiver: Object) -> Variant:
		events.append("middle_before")
		leaf_result = Dispatch._invoke(receiver, NUM, WitnessCohort.METHODS)
		if leaf_result is Failure:
			return leaf_result
		if leaf_result.kind == Completion.Kind.THROW:
			return leaf_result
		events.append("right_getter")
		var right: Variant = Dispatch._invoke(receiver, OBJ, WitnessCohort.METHODS)
		if right is Failure or right.kind == Completion.Kind.THROW:
			return right
		return leaf_result
	func outer(receiver: Object) -> Variant:
		events.append("outer_before")
		middle_result = middle(receiver)
		if middle_result is Failure:
			return middle_result
		if middle_result.kind == Completion.Kind.THROW:
			events.append("source_catch")
			return middle_result
		events.append("outer_after")
		return middle_result


func _initialize() -> void:
	var matches := evaluate()
	var v := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [v.major, v.minor, v.patch, v.status, v.build, str(v.hash).left(9)]
	print("LVAR_VALUE_INHERITANCE " + JSON.stringify({"version": build, "matches": matches}))
	quit(0 if matches.values().all(func(value): return value == true) else 1)


static func evaluate() -> Dictionary:
	var matches := {}
	var parent := ParentRef.new("parent")
	parent.numval = 3.5
	var value = Dispatch._invoke(parent, NUM, WitnessCohort.METHODS)
	matches["virtual_same_instance"] = value is Completion and is_same(parent.observed_receiver.get_ref(), parent)
	matches["parent_super_base_once"] = value is Completion and value.payload == 13.5 and parent.events == ["parent_before", "parent_after"] and parent.numval == 3.5
	var child := GrandchildRef.new("child")
	child.numval = 3.5
	var nested = Dispatch._invoke(child, NUM, WitnessCohort.METHODS)
	matches["grandchild_immediate_parent"] = nested is Completion and nested.payload == 27.0 and child.events == ["grandchild_before", "parent_before", "parent_after", "grandchild_after"]
	matches["grandchild_same_receiver"] = is_same(child.observed_receiver.get_ref(), child)
	child.events.clear()
	child.parent_throw = true
	var abrupt = Dispatch._invoke(child, NUM, WitnessCohort.METHODS)
	matches["parent_throw_same_completion"] = is_same(abrupt, child.emitted)
	matches["parent_throw_same_throwable"] = abrupt is Completion and is_same(abrupt.payload, child.throwable)
	matches["grandchild_throw_stops"] = child.events == ["grandchild_before", "parent_before"]
	var inherited := NoOverrideRef.new("inherited")
	inherited.numval = 4.0
	var inherited_value = Dispatch._invoke(inherited, NUM, WitnessCohort.METHODS)
	matches["no_override_inherits"] = inherited_value is Completion and inherited_value.payload == 14.0 and inherited.events == ["parent_before", "parent_after"]
	var only := ObjOnlyRef.new("obj_only")
	var object := RefCounted.new()
	only.isobj = true
	only.objval = object
	var obj = Dispatch._invoke(only, OBJ, WitnessCohort.METHODS)
	matches["obj_only_admitted"] = obj is Completion and is_same(obj.payload, object) and only.events == ["obj_only_before", "obj_before", "obj_after", "obj_only_after"]
	only.events.clear()
	matches["obj_enrollment_does_not_grant_num"] = Dispatch._invoke(only, NUM, WitnessCohort.METHODS) is Failure and only.events.is_empty()
	matches["production_rejects_witness"] = Dispatch.invoke_num(parent) is Failure
	var refusing := Callers.new()
	var refusal = refusing.outer(only)
	matches["refusal_same_two_callers"] = refusal is Failure and is_same(refusal, refusing.leaf_result) and is_same(refusal, refusing.middle_result)
	matches["refusal_stops_right_and_tail"] = refusing.events == ["outer_before", "middle_before"] and only.events.is_empty()
	matches["refusal_avoids_source_catch"] = not refusing.events.has("source_catch")
	var throwing := Callers.new()
	child.events.clear()
	var thrown = throwing.outer(child)
	matches["throw_same_two_callers"] = thrown is Completion and is_same(thrown, throwing.leaf_result) and is_same(thrown, throwing.middle_result) and is_same(thrown, child.emitted)
	matches["throw_uses_source_catch"] = throwing.events == ["outer_before", "middle_before", "source_catch"] and child.events == ["grandchild_before", "parent_before"]
	var normal := Callers.new()
	parent.events.clear()
	var normal_result = normal.outer(parent)
	matches["normal_callers_continue"] = normal_result is Completion and normal.events == ["outer_before", "middle_before", "right_getter", "outer_after"] and parent.events == ["parent_before", "parent_after", "obj_before", "obj_after"]
	# Change loaded source without hot reload; restore it before returning.
	# These probes never change on-disk project files, even in visible MCP.
	var leaf_script: Script = child.get_script()
	var leaf_source: String = leaf_script.source_code
	leaf_script.source_code = leaf_source + "\n# changed leaf\n"
	child.events.clear()
	matches["changed_leaf_source_refused"] = Dispatch._invoke(child, NUM, WitnessCohort.METHODS) is Failure and child.events.is_empty()
	leaf_script.source_code = leaf_source
	var parent_script: Script = leaf_script.get_base_script()
	var parent_source: String = parent_script.source_code
	parent_script.source_code = parent_source + "\n# changed parent\n"
	child.parent_throw = false
	child.events.clear()
	matches["changed_parent_source_refused"] = Dispatch._invoke(child, NUM, WitnessCohort.METHODS) is Failure and child.events.is_empty()
	parent_script.source_code = parent_source
	var wrong: Dictionary = WitnessCohort.METHODS.duplicate(true)
	for entry in wrong[NUM]:
		if entry.script == GrandchildRef:
			entry.chain = [GrandchildRef]
	child.events.clear()
	matches["wrong_ancestry_refused"] = Dispatch._invoke(child, NUM, wrong) is Failure and child.events.is_empty()
	var unknown := UnknownGrandchild.new("unknown")
	matches["unknown_grandchild_refused"] = Dispatch._invoke(unknown, NUM, WitnessCohort.METHODS) is Failure and unknown.events.is_empty()
	var malformed := MalformedRef.new("malformed")
	matches["malformed_result_refused"] = Dispatch._invoke(malformed, NUM, WitnessCohort.METHODS) is Failure and malformed.events == ["malformed_before"]
	return matches

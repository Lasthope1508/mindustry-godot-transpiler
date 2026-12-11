# Admission/result witness, not ConditionOp or general subclass implementation.
extends SceneTree

const Base = preload("res://src/generated/classes/mindustry/logic/LVar.gd")
const Dispatch = preload("res://src/runtime/LVarValueDispatch.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const NPE = preload("res://src/runtime/java_lang/NullPointerException.gd")

class LegacyOnlyChild:
	extends "res://src/generated/classes/mindustry/logic/LVar.gd"
	var effects: Array = []
	func java_method_obj_1(_args: Array = []) -> Variant:
		effects.append("legacy")
		return null

class CanonicalChild:
	extends LegacyOnlyChild
	func java_invoke_obj__(_args: Array = []) -> Variant:
		effects.append("canonical")
		return Completion.normal_value(null)

class UnknownGrandchild:
	extends CanonicalChild

class Marker:
	extends RefCounted
	const JAVA_QUALIFIED_NAME := "mindustry.logic.LVar"
	func java_invoke_obj__(_args: Array = []) -> Variant:
		return Completion.normal_value(null)


func _initialize() -> void:
	var matches := evaluate()
	var version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	print("LVAR_VALUE_DISPATCH " + JSON.stringify({"version": build, "matches": matches}))
	quit(0 if matches.values().all(func(value): return value == true) else 1)


static func evaluate() -> Dictionary:
	var matches := {}
	var base := Base.new("base")
	var reference := RefCounted.new()
	base.isobj = true
	base.objval = reference
	var obj = Dispatch.invoke_obj(base)
	matches["base_object_identity"] = obj is Completion and is_same(obj.payload, reference)
	base.isobj = false
	matches["base_numeric_object_null"] = Dispatch.invoke_obj(base).payload == null
	base.numval = -17.125
	matches["base_num_double"] = Dispatch.invoke_num(base).payload == -17.125
	base.numval = NAN
	matches["base_num_nan_zero"] = Dispatch.invoke_num(base).payload == 0.0
	base.numval = INF
	matches["base_num_infinity_zero"] = Dispatch.invoke_num(base).payload == 0.0
	base.isobj = true
	matches["base_object_num_truth"] = Dispatch.invoke_num(base).payload == 1.0
	var nil = Dispatch.invoke_obj(null)
	matches["null_is_source_npe"] = nil is Completion and nil.kind == Completion.Kind.THROW and nil.payload.get_script() == NPE
	matches["unknown_script_refused"] = Dispatch.invoke_obj(RefCounted.new()) is Failure
	var child := LegacyOnlyChild.new("child")
	var grandchild := UnknownGrandchild.new("grandchild")
	matches["legacy_child_refused"] = Dispatch.invoke_obj(child) is Failure and Dispatch.invoke_num(child) is Failure
	matches["unknown_grandchild_refused"] = Dispatch.invoke_obj(grandchild) is Failure
	matches["no_legacy_effects"] = not child.effects.has("legacy") and not grandchild.effects.has("legacy")
	matches["no_canonical_effects"] = child.effects.is_empty() and grandchild.effects.is_empty()
	matches["no_marker_admission"] = Dispatch.invoke_obj(Marker.new()) is Failure
	matches["wrong_descriptor_refused"] = Dispatch._invoke(base, "mindustry.logic.LVar.numi()", {}) is Failure
	matches["primitive_result_refused"] = Dispatch._validate_result(0, "mindustry.logic.LVar.num()") is Failure
	matches["void_result_refused"] = Dispatch._validate_result(Completion.normal_void(), "mindustry.logic.LVar.num()") is Failure
	matches["wrong_double_payload_refused"] = Dispatch._validate_result(Completion.normal_value(1), "mindustry.logic.LVar.num()") is Failure
	matches["fake_throw_refused"] = Dispatch._validate_result(Completion.throwing(reference), "mindustry.logic.LVar.obj()") is Failure
	var thrown = Completion.throwing(NPE.new())
	matches["real_throw_preserved"] = is_same(Dispatch._validate_result(thrown, "mindustry.logic.LVar.obj()"), thrown)
	var refusal = Failure.new("nested_refusal", "mindustry.logic.LVar.num()")
	matches["infrastructure_preserved"] = is_same(Dispatch._validate_result(refusal, "mindustry.logic.LVar.num()"), refusal)
	matches["wrong_object_payload_refused"] = Dispatch._validate_result(Completion.normal_value(3), "mindustry.logic.LVar.obj()") is Failure
	return matches

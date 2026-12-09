# Actual SetI receiver calls actual virtual LVar.set; enclosing runOnce is separate.
extends Node

const SetIScript = preload("res://src/generated/classes/mindustry/logic/LExecutor/SetI.gd")
const LVarScript = preload("res://src/generated/classes/mindustry/logic/LVar.gd")
const Virtual = preload("res://tools/runtime_proofs/C08SetIVirtualLVarFixture.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Identity = preload("res://src/runtime/JavaExceptionIdentity.gd")
var proof_state: Dictionary = {}

class Callers:
	extends RefCounted
	var events: Array = []
	var instruction_result: Object
	func middle(instruction: Object):
		events.append("middle_before")
		instruction_result = instruction.java_method_run_0([null])
		if instruction_result.kind == Completion.Kind.THROW:
			return instruction_result
		events.append("middle_after")
		return instruction_result
	func outer(instruction: Object):
		events.append("outer_before")
		var result = middle(instruction)
		if result.kind == Completion.Kind.THROW:
			return result
		events.append("outer_after")
		return result

func _bits(value: float) -> String:
	var bytes := PackedByteArray()
	bytes.resize(8)
	bytes.encode_double(0, value)
	return bytes.hex_encode()

func _snapshot(receiver: Object) -> Array:
	return [receiver.name, receiver.id, receiver.isobj, receiver.constant, receiver.objval, _bits(receiver.numval), receiver.syncTime]

func _same(receiver: Object, before: Array) -> bool:
	var after := _snapshot(receiver)
	for index in range(7):
		if index == 4:
			if not is_same(before[index], after[index]):
				return false
		elif before[index] != after[index]:
			return false
	return true

func get_proof_state() -> Dictionary:
	return proof_state

func _ready() -> void:
	var matches: Dictionary = {}
	for key in "qualified_identity source_field_defaults two_arg_constructor null_constructor_refs source_refs_preserved constant_short_circuit numeric_copy object_alias self_copy normal_void null_to_throws null_from_throws null_preserves_state virtual_exactly_once virtual_normal virtual_throw_identity partial_effects_preserved two_callers_stop normal_callers_continue current_fields repeated_calls source_eval_order unused_null_exec virtual_accepts_null_source".split(" "):
		matches[key] = true
	var empty = SetIScript.new()
	matches.qualified_identity = SetIScript.JAVA_QUALIFIED_NAME == "mindustry.logic.LExecutor.SetI" and SetIScript.JAVA_IMPLEMENTS == ["LInstruction"] and SetIScript.JAVA_ENCLOSING_TYPE == "mindustry.logic.LExecutor"
	matches.source_field_defaults = empty.from == null and empty.to == null
	var nulls = SetIScript.new([null, null])
	matches.null_constructor_refs = nulls.from == null and nulls.to == null
	var numbers := ["0000000000000000", "0000000000000080", "0100000000000000", "0100000000000080", "010000000000f03f", "ffffffffffffef7f", "ffffffffffffefff", "000000000000f07f", "000000000000f0ff", "000000000000f87f"]
	var cases := 0
	for constant_value in [false, true]:
		for old_mode in [false, true]:
			for hex_value in numbers:
				for object_mode in [false, true]:
					var source = LVarScript.new("source", -7, true)
					source.isobj = object_mode
					source.objval = [1]
					source.numval = hex_value.hex_decode().decode_double(0)
					source.syncTime = 97
					var target = LVarScript.new("target", 23, constant_value)
					target.isobj = old_mode
					target.objval = RefCounted.new()
					target.numval = -7.25
					target.syncTime = -79
					var source_before := _snapshot(source)
					var before := _snapshot(target)
					var instruction = SetIScript.new([source, target])
					matches.two_arg_constructor = matches.two_arg_constructor and is_same(instruction.from, source) and is_same(instruction.to, target)
					var result = instruction.java_method_run_0([null])
					matches.normal_void = matches.normal_void and result.kind == Completion.Kind.NORMAL_VOID
					matches.unused_null_exec = matches.unused_null_exec and result.kind == Completion.Kind.NORMAL_VOID
					matches.source_refs_preserved = matches.source_refs_preserved and _same(source, source_before) and is_same(instruction.from, source) and is_same(instruction.to, target)
					if constant_value:
						matches.constant_short_circuit = matches.constant_short_circuit and _same(target, before)
					elif object_mode:
						matches.object_alias = matches.object_alias and target.isobj and is_same(target.objval, source.objval) and _bits(target.numval) == before[5]
					else:
						var invalid := is_nan(source.numval) or is_inf(source.numval)
						var expected: String = "0000000000000000" if invalid else hex_value
						matches.numeric_copy = matches.numeric_copy and not target.isobj and is_same(target.objval, before[4]) and _bits(target.numval) == expected
					matches.source_refs_preserved = matches.source_refs_preserved and target.name == before[0] and target.id == before[1] and target.constant == before[3] and target.syncTime == before[6]
					cases += 1
	var target = LVarScript.new("self")
	target.objval = [1]
	target.numval = NAN
	var self_instruction = SetIScript.new([target, target])
	var self_result = self_instruction.java_method_run_0([null])
	matches.self_copy = self_result.kind == Completion.Kind.NORMAL_VOID and _bits(target.numval) == "0000000000000000" and target.objval == [1] and not target.isobj
	var null_to_result = empty.java_method_run_0([null])
	matches.null_to_throws = null_to_result.kind == Completion.Kind.THROW and Identity.matches_type(null_to_result.payload, "java.lang.NullPointerException")
	var null_from = SetIScript.new([null, target])
	var before := _snapshot(target)
	var null_from_result = null_from.java_method_run_0([null])
	matches.null_from_throws = null_from_result.kind == Completion.Kind.THROW and Identity.matches_type(null_from_result.payload, "java.lang.NullPointerException")
	matches.null_preserves_state = _same(target, before) and null_from.from == null and is_same(null_from.to, target)
	var virtual_target = Virtual.new("virtual")
	virtual_target.constant = true
	var virtual_instruction = SetIScript.new([null, virtual_target])
	var skipped = virtual_instruction.java_method_run_0([null])
	matches.constant_short_circuit = matches.constant_short_circuit and skipped.kind == Completion.Kind.NORMAL_VOID and virtual_target.calls == 0 and virtual_target.numval == 0.0
	matches.source_eval_order = matches.null_to_throws and matches.constant_short_circuit and matches.null_from_throws
	# Java permits an override to accept null; only base set dereferences it.
	var null_virtual_target = Virtual.new("null-accepting")
	var null_virtual_instruction = SetIScript.new([null, null_virtual_target])
	var null_virtual_result = null_virtual_instruction.java_method_run_0([null])
	matches.virtual_accepts_null_source = null_virtual_result.kind == Completion.Kind.NORMAL_VOID and null_virtual_target.calls == 1 and null_virtual_target.source_seen == null and null_virtual_target.numval == 41.0
	virtual_target.constant = false
	var virtual_source = LVarScript.new("source")
	virtual_instruction.from = virtual_source
	var graph := Callers.new()
	var normal_result = graph.outer(virtual_instruction)
	matches.virtual_normal = normal_result.kind == Completion.Kind.NORMAL_VOID and virtual_target.numval == 41.0
	matches.virtual_exactly_once = virtual_target.calls == 1 and is_same(virtual_target.source_seen, virtual_source)
	matches.normal_callers_continue = graph.events == ["outer_before", "middle_before", "middle_after", "outer_after"]
	virtual_target.throws = true
	virtual_target.numval = 0.0
	graph = Callers.new()
	var thrown = graph.outer(virtual_instruction)
	matches.virtual_throw_identity = thrown.kind == Completion.Kind.THROW and is_same(thrown, virtual_target.completion) and is_same(thrown.payload, virtual_target.throwable) and is_same(thrown, graph.instruction_result)
	matches.partial_effects_preserved = virtual_target.numval == 41.0 and virtual_target.calls == 2
	matches.two_callers_stop = graph.events == ["outer_before", "middle_before"]
	var replacement = LVarScript.new("replacement")
	virtual_instruction.to = replacement
	virtual_instruction.from = virtual_source
	virtual_source.numval = 12.0
	var first = virtual_instruction.java_method_run_0([null])
	matches.current_fields = first.kind == Completion.Kind.NORMAL_VOID and replacement.numval == 12.0 and virtual_target.calls == 2
	virtual_source.isobj = true
	virtual_source.objval = [7]
	var second = virtual_instruction.java_method_run_0([null])
	virtual_source.objval.append(8)
	matches.repeated_calls = second.kind == Completion.Kind.NORMAL_VOID and replacement.isobj and is_same(replacement.objval, virtual_source.objval) and replacement.objval == [7, 8] and replacement.numval == 12.0
	var version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	proof_state = {"matches": matches, "cases": cases, "version": build, "scope": "Actual SetI.run to actual LVar.set; two outer fixture callers, enclosing LExecutor loop pending"}
	print("C08_SETI_RUN " + JSON.stringify(proof_state))
	if "--proof-cli" in OS.get_cmdline_user_args():
		var passed := true
		for flag in matches.values():
			passed = passed and flag == true
		get_tree().quit(0 if passed else 1)

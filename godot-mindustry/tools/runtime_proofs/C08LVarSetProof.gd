# N3018 actual generated receiver proof; caller graph is explicit fixture only.
extends Node

const LVarScript = preload("res://src/generated/classes/mindustry/logic/LVar.gd")
const Derived = preload("res://tools/runtime_proofs/C08LVarSetDerivedFixture.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Identity = preload("res://src/runtime/JavaExceptionIdentity.gd")

var proof_state: Dictionary = {}

class CallerGraph:
	extends RefCounted
	var events: Array = []
	var leaf_result: Variant

	func middle(receiver: Object, other: Object):
		events.append("middle_before")
		leaf_result = receiver.java_method_set_14([other])
		if leaf_result.kind == Completion.Kind.THROW:
			return leaf_result
		events.append("middle_after")
		return leaf_result

	func outer(receiver: Object, other: Object):
		events.append("outer_before")
		var completion = middle(receiver, other)
		if completion.kind == Completion.Kind.THROW:
			return completion
		events.append("outer_after")
		return completion


func _bits(value: float) -> String:
	var bytes := PackedByteArray()
	bytes.resize(8)
	bytes.encode_double(0, value)
	return bytes.hex_encode()


func _snapshot(receiver: Object) -> Array:
	return [receiver.name, receiver.id, receiver.isobj, receiver.constant, receiver.objval, _bits(receiver.numval), receiver.syncTime]


func _same_snapshot(receiver: Object, before: Array) -> bool:
	var after := _snapshot(receiver)
	for index in range(7):
		if index == 4:
			if not is_same(after[index], before[index]):
				return false
		elif after[index] != before[index]:
			return false
	return true


func _unrelated(receiver: Object) -> Array:
	return [receiver.name, receiver.id, receiver.constant, receiver.syncTime]


func get_proof_state() -> Dictionary:
	return proof_state


func _ready() -> void:
	var matches: Dictionary = {}
	for key in "normal_void object_identity_preserve_num object_null object_false_like numeric_preserve_obj invalid_positive_zero signed_zero finite_binary64 constant_ignored source_fields_preserved dest_unrelated_preserved self_object_alias self_numeric_alias no_virtual_setters lexical_invalid no_virtual_getters null_throws_npe null_preserves_all_fields two_callers_stop same_throwable_through_callers interleaved_transitions".split(" "):
		matches[key] = true
	var number_hex := ["0000000000000000", "0000000000000080", "0100000000000000", "0100000000000080", "010000000000f03f", "ffffffffffffef7f", "ffffffffffffefff", "000000000000f07f", "000000000000f0ff", "000000000000f87f"]
	var payloads: Array = [null, false, 0, "", [], RefCounted.new()]
	var cases := 0
	for constant_value in [false, true]:
		for old_mode in [false, true]:
			for hex_value in number_hex:
				var value: float = hex_value.hex_decode().decode_double(0)
				for payload in payloads:
					var other = LVarScript.new("source", -17, true)
					other.isobj = true
					other.objval = payload
					other.numval = value
					other.syncTime = 9223372036854775807
					var target = LVarScript.new("target", 19, constant_value)
					target.isobj = old_mode
					target.objval = RefCounted.new()
					target.numval = value
					target.syncTime = -9223372036854775807
					var before := _snapshot(other)
					var unrelated := _unrelated(target)
					var result = target.java_method_set_14([other])
					matches.normal_void = matches.normal_void and result.kind == Completion.Kind.NORMAL_VOID
					var object_ok = target.isobj and is_same(target.objval, payload) and _bits(target.numval) == _bits(value)
					matches.object_identity_preserve_num = matches.object_identity_preserve_num and object_ok
					if payload == null:
						matches.object_null = matches.object_null and object_ok
					else:
						matches.object_false_like = matches.object_false_like and object_ok
					matches.source_fields_preserved = matches.source_fields_preserved and _same_snapshot(other, before)
					matches.dest_unrelated_preserved = matches.dest_unrelated_preserved and _unrelated(target) == unrelated
					matches.constant_ignored = matches.constant_ignored and object_ok
					cases += 1
				var other = LVarScript.new("numeric", 2, true)
				other.numval = value
				other.objval = RefCounted.new()
				var target = LVarScript.new("target", 3, constant_value)
				target.isobj = old_mode
				target.objval = RefCounted.new()
				target.numval = 7.0
				var before := _snapshot(other)
				var stale: Object = target.objval
				var unrelated := _unrelated(target)
				var result = target.java_method_set_14([other])
				var invalid := is_nan(value) or is_inf(value)
				var expected: String = "0000000000000000" if invalid else hex_value
				var numeric_ok = not target.isobj and is_same(target.objval, stale) and _bits(target.numval) == expected
				matches.normal_void = matches.normal_void and result.kind == Completion.Kind.NORMAL_VOID
				matches.numeric_preserve_obj = matches.numeric_preserve_obj and numeric_ok
				matches.constant_ignored = matches.constant_ignored and numeric_ok
				matches.source_fields_preserved = matches.source_fields_preserved and _same_snapshot(other, before)
				matches.dest_unrelated_preserved = matches.dest_unrelated_preserved and _unrelated(target) == unrelated
				if invalid:
					matches.invalid_positive_zero = matches.invalid_positive_zero and numeric_ok
				elif value == 0.0:
					matches.signed_zero = matches.signed_zero and numeric_ok
				else:
					matches.finite_binary64 = matches.finite_binary64 and numeric_ok
				cases += 1
	var self_object = LVarScript.new("self", 4, true)
	self_object.isobj = true
	self_object.objval = [1]
	self_object.numval = NAN
	var self_before := _snapshot(self_object)
	self_object.java_method_set_14([self_object])
	matches.self_object_alias = _same_snapshot(self_object, self_before)
	for hex_value in number_hex:
		var self_number = LVarScript.new("self", 5, true)
		self_number.numval = hex_value.hex_decode().decode_double(0)
		var expected: String = "0000000000000000" if is_nan(self_number.numval) or is_inf(self_number.numval) else hex_value
		self_number.objval = RefCounted.new()
		var stale: Object = self_number.objval
		self_number.java_method_set_14([self_number])
		matches.self_numeric_alias = matches.self_numeric_alias and _bits(self_number.numval) == expected and is_same(stale, self_number.objval)
	var derived = Derived.new("derived", 6, true)
	derived.numval = 17.0
	var derived_source = Derived.new("source", 7, true)
	derived_source.numval = NAN
	var derived_result = derived.java_method_set_14([derived_source])
	matches.normal_void = matches.normal_void and derived_result != null and derived_result.kind == Completion.Kind.NORMAL_VOID
	matches.lexical_invalid = _bits(derived.numval) == "0000000000000000"
	matches.no_virtual_setters = derived.calls.is_empty()
	matches.no_virtual_getters = derived_source.calls.is_empty()
	var null_before := _snapshot(derived)
	var graph := CallerGraph.new()
	var null_result = graph.outer(derived, null)
	matches.null_throws_npe = null_result.kind == Completion.Kind.THROW and Identity.matches_type(null_result.payload, "java.lang.NullPointerException")
	matches.null_preserves_all_fields = _same_snapshot(derived, null_before)
	matches.two_callers_stop = graph.events == ["outer_before", "middle_before"]
	matches.same_throwable_through_callers = is_same(null_result, graph.leaf_result) and is_same(null_result.payload, graph.leaf_result.payload)
	var transition_target = LVarScript.new("transitions")
	var transition_source = LVarScript.new("source")
	transition_source.isobj = true
	transition_source.objval = [1]
	transition_target.numval = -0.0
	transition_target.java_method_set_14([transition_source])
	transition_source.objval.append(2)
	var alias_ok = is_same(transition_target.objval, transition_source.objval) and transition_target.objval == [1, 2]
	transition_source.isobj = false
	transition_source.numval = 4.0
	transition_target.java_method_set_14([transition_source])
	matches.interleaved_transitions = alias_ok and not transition_target.isobj and transition_target.numval == 4.0 and is_same(transition_target.objval, transition_source.objval)
	var version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	proof_state = {"matches": matches, "cases": cases, "version": build, "scope": "LVar.set generated body; caller fixture, not LExecutor live integration"}
	print("C08_LVAR_SET " + JSON.stringify(proof_state))
	if "--proof-cli" in OS.get_cmdline_user_args():
		var passed := true
		for flag in matches.values():
			passed = passed and flag == true
		get_tree().quit(0 if passed else 1)

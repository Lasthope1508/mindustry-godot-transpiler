# Compatibility-only failure of the generated invocation infrastructure.
# This is neither a Java value nor a Java Throwable/Completion kind.
# Participating callers propagate this exact instance BEFORE source control flow.
# No source-method credit. Cohort admission is implemented separately.
extends RefCounted

var _reason: String
var _source_descriptor: String

var reason: String:
	get:
		return _reason

var source_descriptor: String:
	get:
		return _source_descriptor


func _init(failure_reason: String, descriptor: String) -> void:
	_reason = failure_reason
	_source_descriptor = descriptor

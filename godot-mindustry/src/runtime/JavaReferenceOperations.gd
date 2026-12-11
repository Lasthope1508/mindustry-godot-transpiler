# Checked receiver operation for future generated field/invocation lowering.
# JLS 15.11.1: instance field access through null throws NullPointerException.
# This does not read a field or implement invocation-argument evaluation order.
# Throwable identity is available; full Throwable state/behavior remains pending.
extends RefCounted

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const NullPointerException = preload("res://src/runtime/java_lang/NullPointerException.gd")


static func require_receiver(receiver: Object) -> Completion:
	if receiver == null:
		return Completion.throwing(NullPointerException.new())
	return Completion.normal_value(receiver)

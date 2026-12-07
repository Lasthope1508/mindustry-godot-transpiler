extends "res://src/generated/classes/mindustry/logic/LVar.gd"

var calls: Array = []
var receivers: Array = []

func java_method_setnum_11(_args: Array = []) -> void:
	calls.append(_args.duplicate())
	receivers.append(get_instance_id())

# N3017 proof-only derived receiver; not gameplay implementation.
extends "res://src/generated/classes/mindustry/logic/LVar.gd"

var num_calls: int = 0
var num_or_nan_calls: int = 0
var receiver_ids: Array = []
var argument_rows: Array = []
var num_return: float = 42.875
var num_or_nan_return: float = NAN

func java_method_num_4(_args: Array = []) -> float:
	num_calls += 1
	receiver_ids.append(get_instance_id())
	argument_rows.append(_args.duplicate())
	# Deliberate observable override effect, test-only source subclass behavior.
	syncTime += 1
	return num_return

func java_method_numOrNan_5(_args: Array = []) -> float:
	num_or_nan_calls += 1
	syncTime += 100
	return num_or_nan_return

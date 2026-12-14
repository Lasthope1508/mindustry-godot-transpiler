# Generated from Mindustry upstream.
# Source: mindustry/entities/pattern/ShootSpread.java
# Do not edit by hand.
extends "res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd"

const JAVA_METADATA_mindustry_entities_pattern_ShootSpread := {"JAVA_CONSTRUCTORS": [{"modifiers": ["public"], "name": "ShootSpread", "parameters": [{"name": "shots", "type": "int", "varargs": false}, {"name": "spread", "type": "float", "varargs": false}]}, {"modifiers": ["public"], "name": "ShootSpread", "parameters": []}], "JAVA_ENCLOSING_TYPE": "", "JAVA_ENUM_CONSTANTS": [], "JAVA_EXTENDS": "ShootPattern", "JAVA_FIELDS": [{"modifiers": ["public"], "name": "spread", "type": "float"}], "JAVA_IMPLEMENTS": [], "JAVA_KIND": "class", "JAVA_METHODS": [{"modifiers": ["public", "static"], "name": "circle", "parameters": [{"name": "points", "type": "int", "varargs": false}], "return_type": "ShootSpread"}, {"modifiers": ["public"], "name": "shoot", "parameters": [{"name": "totalShots", "type": "int", "varargs": false}, {"name": "handler", "type": "BulletHandler", "varargs": false}, {"name": "barrelIncrementer", "type": "Runnable", "varargs": false}], "return_type": ""}], "JAVA_NAME": "ShootSpread", "JAVA_PACKAGE": "mindustry.entities.pattern", "JAVA_QUALIFIED_NAME": "mindustry.entities.pattern.ShootSpread", "JAVA_RESOLVED_SIGNATURES": [{"method": "java_invoke_shoot__int_BulletHandler_Runnable", "resolved_parameter_types": ["int", "mindustry.entities.pattern.ShootPattern.BulletHandler", "java.lang.Runnable"], "source_descriptor": "mindustry.entities.pattern.ShootSpread.shoot(int,mindustry.entities.pattern.ShootPattern.BulletHandler,java.lang.Runnable)"}]}

var spread: float = 5.0
func _init(_args: Array = []):
	assert(_args.size() in [0, 2], "ShootSpread source constructors require zero or two arguments")
	if _args.size() == 2:
		assert(typeof(_args[0]) == TYPE_INT and _args[0] >= -2147483648 and _args[0] <= 2147483647, "ShootSpread.shots requires int32")
		assert(typeof(_args[1]) in [TYPE_INT, TYPE_FLOAT], "ShootSpread.spread requires float")
		self.shots = _args[0]
		self.spread = PackedFloat32Array([_args[1]])[0]

static func java_method_circle_0(_args: Array = []) -> Variant:
	assert(_args.size() == 1, "ShootSpread.circle requires one source argument")
	assert(typeof(_args[0]) == TYPE_INT and _args[0] >= -2147483648 and _args[0] <= 2147483647, "ShootSpread.points requires int32")
	var points: int = _args[0]
	var _java_points_float: float = PackedFloat32Array([points])[0]
	var _java_spread: float = INF if points == 0 else PackedFloat32Array([360.0 / _java_points_float])[0]
	return load("res://src/generated/classes/mindustry/entities/pattern/ShootSpread.gd").new([points, _java_spread])

func java_invoke_shoot__int_BulletHandler_Runnable(_args: Array = []) -> Variant:
	assert(_args.size() == 3, "ShootSpread.shoot requires three source arguments")
	assert(typeof(_args[0]) == TYPE_INT and _args[0] >= -2147483648 and _args[0] <= 2147483647, "ShootSpread.totalShots requires int32")
	var handler: Object = _args[1]
	var i: int = 0
	while i < shots:
		var _java_left: float = PackedFloat32Array([PackedFloat32Array([i])[0] * PackedFloat32Array([spread])[0]])[0]
		var _java_shots_minus_one: int = (shots - 1) & 0xffffffff
		if _java_shots_minus_one >= 2147483648:
			_java_shots_minus_one -= 4294967296
		var _java_right_product: float = PackedFloat32Array([PackedFloat32Array([_java_shots_minus_one])[0] * PackedFloat32Array([spread])[0]])[0]
		var _java_right: float = PackedFloat32Array([_java_right_product / 2.0])[0]
		var angleOffset: float = PackedFloat32Array([_java_left - _java_right])[0]
		var _java_first_delay: float = PackedFloat32Array([firstShotDelay])[0]
		var _java_shot_delay: float = PackedFloat32Array([shotDelay])[0]
		var _java_product: float = PackedFloat32Array([_java_shot_delay * PackedFloat32Array([i])[0]])[0]
		var _java_delay: float = PackedFloat32Array([_java_first_delay + _java_product])[0]
		var _java_handler_completion = load("res://src/runtime/JavaReferenceOperations.gd").require_receiver(handler)
		if _java_handler_completion.kind == load("res://src/runtime/JavaCompletion.gd").Kind.THROW:
			return _java_handler_completion
		var _java_shoot_completion = handler.java_invoke_shoot__float_float_float_float([0.0, 0.0, angleOffset, _java_delay])
		if _java_shoot_completion.kind == load("res://src/runtime/JavaCompletion.gd").Kind.THROW:
			return _java_shoot_completion
		assert(_java_shoot_completion.kind == load("res://src/runtime/JavaCompletion.gd").Kind.NORMAL_VOID, "BulletHandler requires a participating source void override")
		i += 1
	return load("res://src/runtime/JavaCompletion.gd").normal_void()

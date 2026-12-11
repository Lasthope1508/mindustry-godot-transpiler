# Actual interface default4 -> virtual concrete5, not ShootPattern/Weapon loop closure.
extends Node

const Handler = preload("res://src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd")
const Fixture = preload("res://tools/runtime_proofs/C08BulletHandlerFixture.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const RegistryRuntime = preload("res://src/game/SourceGeneratedClassRuntime.gd")
var proof_state: Dictionary = {}

class Callers:
	extends RefCounted
	var events: Array = []
	var default_result: Object
	func middle(handler: Object, values: Array):
		events.append("middle_before")
		default_result = handler.java_invoke_shoot__float_float_float_float(values)
		if default_result.kind == Completion.Kind.THROW:
			return default_result
		events.append("middle_after")
		return default_result
	func outer(handler: Object, values: Array):
		events.append("outer_before")
		var result = middle(handler, values)
		if result.kind == Completion.Kind.THROW:
			return result
		events.append("outer_after")
		return result

func _bits(value: float) -> String:
	return PackedFloat32Array([value]).to_byte_array().hex_encode()

func get_proof_state() -> Dictionary:
	return proof_state

func _ready() -> void:
	var matches: Dictionary = {}
	for key in "abstract_interface source_identity default_is_instance same_receiver exactly_once float_bits null_mover normal_void same_throwable same_completion partial_side_effect two_callers_stop normal_callers_continue no_post_throw interleaved_handlers abstract_registry_loading".split(" "):
		matches[key] = true
	var interface_script: GDScript = load("res://src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd")
	matches.abstract_interface = interface_script.is_abstract()
	var registry_entries: Array = [{"java_package": "mindustry.entities.pattern", "java_name": "ShootPattern.BulletHandler", "gdscript_path": interface_script.resource_path}]
	var loaded: Dictionary = RegistryRuntime.load_all_classes(registry_entries)
	var selected: Dictionary = RegistryRuntime.load_selected_classes(["ShootPattern.BulletHandler"], registry_entries)
	matches.abstract_registry_loading = RegistryRuntime._new_inspection_instance(interface_script) == null and loaded.scripts.size() == 1 and loaded.instances.is_empty() and loaded.load_failures.is_empty() and loaded.instance_failures.is_empty() and selected.class_names == ["ShootPattern.BulletHandler"] and selected.instance_names.is_empty() and selected.instances.is_empty() and selected.scripts.size() == 1 and selected.load_failures.is_empty() and selected.instance_failures.is_empty() and selected.missing_classes.is_empty()
	matches.source_identity = Handler.JAVA_KIND == "interface" and Handler.JAVA_QUALIFIED_NAME == "mindustry.entities.pattern.ShootPattern.BulletHandler" and Handler.JAVA_FIELDS == [] and Handler.JAVA_CONSTRUCTORS == []
	var handler = Fixture.new()
	matches.default_is_instance = handler.has_method("java_invoke_shoot__float_float_float_float") and handler.get_script().get_base_script() == Handler
	var patterns := ["00000000", "00000080", "01000000", "ffff7f7f", "0100803f", "0000807f", "000080ff", "0000c07f"]
	var cases := 0
	var rows: Array = []
	for pattern in patterns:
		for index in range(4):
			var values: Array = [1.0, 2.0, 3.0, 4.0]
			values[index] = pattern.hex_decode().decode_float(0)
			var result = handler.java_invoke_shoot__float_float_float_float(values)
			cases += 1
			matches.exactly_once = matches.exactly_once and handler.calls == cases
			matches.same_receiver = matches.same_receiver and handler.phase == "entered"
			matches.normal_void = matches.normal_void and result.kind == Completion.Kind.NORMAL_VOID
			matches.null_mover = matches.null_mover and handler.seen_args.size() == 5 and handler.seen_args[4] == null
			for argument in range(4):
				matches.float_bits = matches.float_bits and _bits(handler.seen_args[argument]) == _bits(values[argument])
			var row: PackedStringArray = []
			for argument in range(4):
				row.append(str(PackedFloat32Array([handler.seen_args[argument]]).to_byte_array().decode_u32(0)))
			rows.append(",".join(row))
	var normal = Fixture.new()
	var graph := Callers.new()
	var normal_result = graph.outer(normal, [1.0, 2.0, 3.0, 4.0])
	matches.normal_callers_continue = normal_result.kind == Completion.Kind.NORMAL_VOID and graph.events == ["outer_before", "middle_before", "middle_after", "outer_after"]
	var failing = Fixture.new()
	failing.throws = true
	graph = Callers.new()
	var thrown = graph.outer(failing, [1.0, 2.0, 3.0, 4.0])
	matches.same_throwable = thrown.kind == Completion.Kind.THROW and is_same(thrown.payload, failing.throwable)
	matches.same_completion = is_same(thrown, failing.last_completion) and is_same(thrown, graph.default_result)
	matches.partial_side_effect = failing.calls == 1 and failing.phase == "entered" and failing.seen_args.size() == 5
	matches.two_callers_stop = graph.events == ["outer_before", "middle_before"]
	matches.no_post_throw = thrown.kind != Completion.Kind.NORMAL_VOID and normal.calls == 1
	var interleaved = normal.java_invoke_shoot__float_float_float_float([0.0, -0.0, 3.0, 4.0])
	var thrown_again = failing.java_invoke_shoot__float_float_float_float([0.0, -0.0, 3.0, 4.0])
	matches.interleaved_handlers = interleaved.kind == Completion.Kind.NORMAL_VOID and thrown_again.kind == Completion.Kind.THROW and is_same(thrown_again.payload, failing.throwable) and normal.calls == 2 and failing.calls == 2
	var version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	proof_state = {"matches": matches, "cases": cases, "rows": rows, "version": build, "scope": "Actual BulletHandler default interface and concrete callback fixture; no shooting/game loop closure"}
	print("C08_BULLET_HANDLER_DEFAULT " + JSON.stringify(proof_state))
	if "--proof-cli" in OS.get_cmdline_user_args():
		var passed := true
		for flag in matches.values():
			passed = passed and flag == true
		get_tree().quit(0 if passed else 1)

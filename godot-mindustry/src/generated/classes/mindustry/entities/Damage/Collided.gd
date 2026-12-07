# Generated from Mindustry upstream.
# Source: mindustry/entities/Damage.java
# Do not edit by hand.
extends RefCounted

const JAVA_QUALIFIED_NAME := "mindustry.entities.Damage.Collided"
const JAVA_ENCLOSING_TYPE := "mindustry.entities.Damage"
const JAVA_PACKAGE := "mindustry.entities"
const JAVA_KIND := "class"
const JAVA_NAME := "Collided"
const JAVA_EXTENDS := ""
const JAVA_IMPLEMENTS := ["Pool.Poolable"]
const JAVA_FIELDS := [{"modifiers": ["public"], "name": "x", "type": "float"}, {"modifiers": ["public"], "name": "y", "type": "float"}, {"modifiers": ["public"], "name": "target", "type": "Teamc"}]
const JAVA_CONSTRUCTORS := []
const JAVA_METHODS := [{"modifiers": ["public"], "name": "set", "parameters": [{"name": "x", "type": "float", "varargs": false}, {"name": "y", "type": "float", "varargs": false}, {"name": "target", "type": "Teamc", "varargs": false}], "return_type": "Collided"}, {"modifiers": ["public"], "name": "reset", "parameters": [], "return_type": ""}]
const JAVA_ENUM_CONSTANTS := []

var x: float = 0.0
var y: float = 0.0
var target: Variant = null

func java_method_set_0(_args: Array = []) -> Variant:
	self.x = PackedFloat32Array([_args[0]])[0]
	self.y = PackedFloat32Array([_args[1]])[0]
	self.target = _args[2]
	return self


func java_method_reset_1(_args: Array = []) -> void:
	self.target = null

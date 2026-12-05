# Generated from Mindustry upstream.
# Source: mindustry/entities/units/StatusEntry.java
# Do not edit by hand.
extends RefCounted

const JAVA_PACKAGE := "mindustry.entities.units"
const JAVA_KIND := "class"
const JAVA_NAME := "StatusEntry"
const JAVA_EXTENDS := ""
const JAVA_IMPLEMENTS := []
const JAVA_FIELDS := [{"modifiers": ["public"], "name": "effect", "type": "StatusEffect"}, {"modifiers": ["public"], "name": "time", "type": "float"}, {"modifiers": ["public"], "name": "damageTime", "type": "float"}, {"modifiers": ["public"], "name": "damageMultiplier", "type": "float"}, {"modifiers": ["public"], "name": "healthMultiplier", "type": "float"}, {"modifiers": ["public"], "name": "speedMultiplier", "type": "float"}, {"modifiers": ["public"], "name": "reloadMultiplier", "type": "float"}, {"modifiers": ["public"], "name": "buildSpeedMultiplier", "type": "float"}, {"modifiers": ["public"], "name": "dragMultiplier", "type": "float"}, {"modifiers": ["public"], "name": "armorOverride", "type": "float"}]
const JAVA_CONSTRUCTORS := []
const JAVA_METHODS := [{"modifiers": ["public"], "name": "set", "parameters": [{"name": "effect", "type": "StatusEffect", "varargs": false}, {"name": "time", "type": "float", "varargs": false}], "return_type": "StatusEntry"}]
const JAVA_ENUM_CONSTANTS := []
const source_status_entry_state := preload("res://src/game/SourceStatusEntryState.gd")

var effect: Variant = null
var time: float = 0.0
var damageTime: float = 0.0
var damageMultiplier: float = 1.0
var healthMultiplier: float = 1.0
var speedMultiplier: float = 1.0
var reloadMultiplier: float = 1.0
var buildSpeedMultiplier: float = 1.0
var dragMultiplier: float = 1.0
var armorOverride: float = -1.0

func java_method_set_0(_args: Array = []) -> Variant:
	assert(_args.size() == 2, "StatusEntry.set requires its two source arguments")
	var frame: Dictionary = source_status_entry_state.source_status_entry_set_state({"effect": self.effect, "time": self.time, "damageTime": self.damageTime, "damageMultiplier": self.damageMultiplier, "healthMultiplier": self.healthMultiplier, "speedMultiplier": self.speedMultiplier, "reloadMultiplier": self.reloadMultiplier, "buildSpeedMultiplier": self.buildSpeedMultiplier, "dragMultiplier": self.dragMultiplier, "armorOverride": self.armorOverride}, _args[0], _args[1])["entry"]
	self.effect = frame["effect"]
	self.time = frame["time"]
	return self

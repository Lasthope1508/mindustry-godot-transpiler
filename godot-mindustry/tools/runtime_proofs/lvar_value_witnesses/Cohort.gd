# Generated proof-only cohort. NEVER enroll in production.
extends RefCounted

const Base = preload("res://src/generated/classes/mindustry/logic/LVar.gd")
const ParentRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/Parent.gd")
const GrandchildRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/Grandchild.gd")
const NoOverrideRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/NoOverride.gd")
const ObjOnlyRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/ObjOnly.gd")
const MalformedRef = preload("res://tools/runtime_proofs/lvar_value_witnesses/Malformed.gd")

const METHODS := {
	"mindustry.logic.LVar.obj()": [
		{"script": ParentRef, "chain": [ParentRef, Base],
		 "sha256": "c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "chain_sha256": ["c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "3d9ff14da8613177589f857788f7f0a48b59a9cc42d3f30b4151203aee941eea"]},
		{"script": GrandchildRef, "chain": [GrandchildRef, ParentRef, Base],
		 "sha256": "7ea6ce989715b1b1a9e1b640b90ecb13511fef1e6d478f072fdb75a1ca15e0d0", "chain_sha256": ["7ea6ce989715b1b1a9e1b640b90ecb13511fef1e6d478f072fdb75a1ca15e0d0", "c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "3d9ff14da8613177589f857788f7f0a48b59a9cc42d3f30b4151203aee941eea"]},
		{"script": NoOverrideRef, "chain": [NoOverrideRef, ParentRef, Base],
		 "sha256": "2d13d321ab75134c54555cb456696435d4e442ad0dca9f5a37c79dcf1fefa406", "chain_sha256": ["2d13d321ab75134c54555cb456696435d4e442ad0dca9f5a37c79dcf1fefa406", "c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "3d9ff14da8613177589f857788f7f0a48b59a9cc42d3f30b4151203aee941eea"]},
		{"script": ObjOnlyRef, "chain": [ObjOnlyRef, ParentRef, Base],
		 "sha256": "a4612448ed3ab1679136880b3ba9b04013833e6ab75e31040b67ca28d79cbf65", "chain_sha256": ["a4612448ed3ab1679136880b3ba9b04013833e6ab75e31040b67ca28d79cbf65", "c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "3d9ff14da8613177589f857788f7f0a48b59a9cc42d3f30b4151203aee941eea"]},
	],
	"mindustry.logic.LVar.num()": [
		{"script": ParentRef, "chain": [ParentRef, Base],
		 "sha256": "c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "chain_sha256": ["c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "3d9ff14da8613177589f857788f7f0a48b59a9cc42d3f30b4151203aee941eea"]},
		{"script": GrandchildRef, "chain": [GrandchildRef, ParentRef, Base],
		 "sha256": "7ea6ce989715b1b1a9e1b640b90ecb13511fef1e6d478f072fdb75a1ca15e0d0", "chain_sha256": ["7ea6ce989715b1b1a9e1b640b90ecb13511fef1e6d478f072fdb75a1ca15e0d0", "c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "3d9ff14da8613177589f857788f7f0a48b59a9cc42d3f30b4151203aee941eea"]},
		{"script": NoOverrideRef, "chain": [NoOverrideRef, ParentRef, Base],
		 "sha256": "2d13d321ab75134c54555cb456696435d4e442ad0dca9f5a37c79dcf1fefa406", "chain_sha256": ["2d13d321ab75134c54555cb456696435d4e442ad0dca9f5a37c79dcf1fefa406", "c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "3d9ff14da8613177589f857788f7f0a48b59a9cc42d3f30b4151203aee941eea"]},
		{"script": MalformedRef, "chain": [MalformedRef, ParentRef, Base],
		 "sha256": "478e36328878e3babd061e597cefb2006c83a9d484f77965e1ea1aee5b197940", "chain_sha256": ["478e36328878e3babd061e597cefb2006c83a9d484f77965e1ea1aee5b197940", "c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162", "3d9ff14da8613177589f857788f7f0a48b59a9cc42d3f30b4151203aee941eea"]},
	],
}

"""Positive linkage for declared generated bindings; no historical exemptions."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
RESOURCE='res://src/generated/classes/mindustry/entities/Damage/Collided.gd'


class GeneratedReceiverBindingCatalogTests(unittest.TestCase):
    def test_emitted_manifest_covers_actual_registry_including_nested_receivers(self):
        generated=ROOT/'godot-mindustry/src/generated'
        text=(generated/'GeneratedClassRegistry.gd').read_text(encoding='utf8')
        classes=json.loads(next(line.split(' := ',1)[1] for line in text.splitlines() if line.startswith('const CLASSES := ')))
        paths=[entry['gdscript_path'].removeprefix('res://src/generated/classes/') for entry in classes]
        emitted=json.loads((generated/'emitted_classes.json').read_text(encoding='utf8'))
        self.assertEqual(emitted['files'],paths)
        self.assertEqual(emitted['emitted_file_count'],len(paths))
        for path in ['mindustry/logic/LExecutor/SetI.gd','mindustry/entities/pattern/ShootPattern/BulletHandler.gd']:
            self.assertIn(path,emitted['files'])

    def test_declared_binding_rejects_each_identity_or_abi_drift(self):
        from mindustry_port.generated_bindings import validate_generated_bindings
        from register_c08_damage_collided_set import method_symbol
        record=method_symbol('set')
        registry={'symbols':{'selected':record}}
        report=validate_generated_bindings(ROOT/'godot-mindustry',registry)
        self.assertEqual(report['errors'],[])
        self.assertEqual(report['validated_methods'],1)
        mutations={'resource':'res://../outside.gd','java_qualified_name':'mindustry.entities.Collided',
                   'java_enclosing_type':'wrong.Outer','method':'java_method_reset_1',
                   'source_index':1,'source_params':[], 'return_type':'void','source_return_type':'void',
                   'static':True,'fields':{'x':'int'},'implicit_noarg_constructor':False}
        for key,value in mutations.items():
            with self.subTest(key=key):
                changed=copy.deepcopy(registry)
                changed['symbols']['selected']['generated_binding'][key]=value
                self.assertTrue(validate_generated_bindings(ROOT/'godot-mindustry',changed)['errors'])
        for key in ['godot_owner','generated_owner']:
            with self.subTest(owner=key):
                changed=copy.deepcopy(registry)
                changed['symbols']['selected'][key]='Disconnected.java_method_set_0'
                self.assertTrue(validate_generated_bindings(ROOT/'godot-mindustry',changed)['errors'])

    def test_duplicate_and_null_stub_or_fake_declaration_rejected(self):
        from mindustry_port.generated_bindings import validate_generated_bindings
        from register_c08_damage_collided_set import method_symbol
        record=method_symbol('set')
        duplicate={'symbols':{'one':record,'two':copy.deepcopy(record)}}
        self.assertTrue(validate_generated_bindings(ROOT/'godot-mindustry',duplicate)['errors'])
        path=Path(RESOURCE.removeprefix('res://'))
        original=(ROOT/'godot-mindustry'/path).read_text(encoding='utf8')
        declaration='func java_method_set_0(_args: Array = []) -> Variant:'
        body='\tself.x = PackedFloat32Array([_args[0]])[0]\n\tself.y = PackedFloat32Array([_args[1]])[0]\n\tself.target = _args[2]\n\treturn self'
        for source in [original.replace(body,'\treturn null'),original.replace(declaration,'# '+declaration),
                       original.replace(declaration,'var fake = """\n'+declaration+'\n"""\nfunc other(_args: Array = []) -> Variant:')]:
            with self.subTest(source=source[-200:]),tempfile.TemporaryDirectory() as temporary:
                target=Path(temporary)/path;target.parent.mkdir(parents=True);target.write_text(source,encoding='utf8')
                self.assertTrue(validate_generated_bindings(Path(temporary),{'symbols':{'selected':record}})['errors'])

    def test_historical_unbound_metadata_is_not_retroactively_claimed(self):
        from mindustry_port.generated_bindings import validate_generated_bindings
        report=validate_generated_bindings(ROOT/'godot-mindustry',{'symbols':{'legacy':{'generated_owner':'LVar.java_method_obj_1'}}})
        self.assertEqual(report['errors'],[])
        self.assertEqual(report['validated_methods'],0)

    def test_enclosing_package_cannot_be_replaced_by_same_leaf_name(self):
        from mindustry_port.generated_bindings import validate_generated_bindings
        from register_c08_damage_collided_set import method_symbol
        record=method_symbol('set')
        record['generated_binding']['java_enclosing_type']='wrong.Damage'
        path=Path(RESOURCE.removeprefix('res://'))
        source=(ROOT/'godot-mindustry'/path).read_text(encoding='utf8').replace(
            'const JAVA_ENCLOSING_TYPE := "mindustry.entities.Damage"',
            'const JAVA_ENCLOSING_TYPE := "wrong.Damage"')
        with tempfile.TemporaryDirectory() as temporary:
            target=Path(temporary)/path;target.parent.mkdir(parents=True);target.write_text(source,encoding='utf8')
            self.assertTrue(validate_generated_bindings(Path(temporary),{'symbols':{'selected':record}})['errors'])

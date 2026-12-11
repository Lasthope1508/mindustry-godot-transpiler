"""Own child metadata and a validated source base are required together."""
import copy
import json
import re
from pathlib import Path
import shutil
import tempfile
import unittest
from mindustry_port.generated_bindings import validate_generated_bindings
from mindustry_port.java_signatures import selected_virtual_signature
from register_c08_shoot_pattern_actual import records as base_records

PROJECT=Path(__file__).resolve().parents[3]/'godot-mindustry'
RESOURCE='res://src/generated/classes/mindustry/entities/pattern/ShootSpread.gd'
CONTAINER='JAVA_METADATA_mindustry_entities_pattern_ShootSpread'
BASE='res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd'
BASE_KEY='source_shoot_pattern_actual.shoot3'


def binding_record(index):
    text=(PROJECT/RESOURCE.removeprefix('res://')).read_text(encoding='utf8')
    metadata=json.loads(next(line.split(' := ',1)[1] for line in text.splitlines() if line.startswith('const '+CONTAINER+' := ')))
    method=metadata['JAVA_METHODS'][index];qualified='mindustry.entities.pattern.ShootSpread'
    physical='java_method_circle_0' if index==0 else selected_virtual_signature(qualified,method)['method']
    owner='ShootSpread.'+physical
    binding=dict(resource=RESOURCE,metadata_container=CONTAINER,base_resource=BASE,base_binding_symbol=BASE_KEY,
        inherited_fields={'shots':'int','firstShotDelay':'float','shotDelay':'float'},
        java_qualified_name=qualified,java_enclosing_type='',method=physical,source_method=method['name'],
        source_index=index,source_params=method['parameters'],source_modifiers=method['modifiers'],
        source_return_type=method['return_type'] or 'void',return_type='Variant',static=index==0,
        fields={'spread':'float'},implicit_noarg_constructor=False,
        constructor=dict(kind='source_overloads_array',source_overloads=metadata['JAVA_CONSTRUCTORS']))
    if index==1:
        binding.update(dispatch_kind='java_signature_virtual',resolved_signature=selected_virtual_signature(qualified,method),
            completion_transport=dict(resource='res://src/runtime/JavaCompletion.gd',normal='NORMAL_VOID',abrupt='THROW'))
    return dict(godot_owner=owner,generated_owner=owner,generated_binding=binding)


def registry():
    base,_,_=base_records()
    return {'symbols':{BASE_KEY:copy.deepcopy(base[BASE_KEY]),'circle':binding_record(0),'shoot':binding_record(1)}}


class GeneratedInheritedBindingTests(unittest.TestCase):
    def test_self_consistent_child_contract_forgery_is_rejected(self):
        original=(PROJECT/RESOURCE.removeprefix('res://')).read_text(encoding='utf8')
        metadata_line=next(line for line in original.splitlines() if line.startswith('const '+CONTAINER+' := '))
        for mutation in ['indexed_virtual','nested_identity','implicit_constructor','constructor_parameter','constructor_visibility','constructor_order','legacy_shadow','missing_completion']:
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary)
                for relative in [RESOURCE.removeprefix('res://'),BASE.removeprefix('res://'),'src/runtime/JavaCompletion.gd']:
                    p=root/relative;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(PROJECT/relative,p)
                selected=registry();metadata=json.loads(metadata_line.split(' := ',1)[1]);text=original
                children=[selected['symbols'][key] for key in ['circle','shoot']]
                if mutation=='indexed_virtual':
                    entry=children[1];binding=entry['generated_binding']
                    binding.update(dispatch_kind='indexed_wrapper',method='java_method_shoot_1')
                    entry.update(godot_owner='ShootSpread.java_method_shoot_1',generated_owner='ShootSpread.java_method_shoot_1')
                    text=text.replace('func '+selected_virtual_signature('mindustry.entities.pattern.ShootSpread',metadata['JAVA_METHODS'][1])['method']+'(', 'func java_method_shoot_1(',1)
                elif mutation=='nested_identity':
                    metadata.update(JAVA_PACKAGE='mindustry.entities',JAVA_ENCLOSING_TYPE='mindustry.entities.pattern')
                    for entry in children:
                        entry['generated_binding']['java_enclosing_type']='mindustry.entities.pattern'
                        for key in ['godot_owner','generated_owner']:entry[key]='pattern.'+entry[key]
                elif mutation=='implicit_constructor':
                    metadata['JAVA_CONSTRUCTORS']=[]
                    text=re.sub(r'^func _init\([^\n]*\n(?:[\t ].*\n|\n)*','',text,flags=re.M)
                    for entry in children:entry['generated_binding']['implicit_noarg_constructor']=True
                elif mutation.startswith('constructor_'):
                    constructors=metadata['JAVA_CONSTRUCTORS']
                    if mutation=='constructor_parameter':constructors[0]['parameters'][0]['type']='long'
                    elif mutation=='constructor_visibility':constructors[0]['modifiers']=[]
                    else:constructors.reverse()
                    for entry in children:entry['generated_binding']['constructor']['source_overloads']=copy.deepcopy(constructors)
                elif mutation=='legacy_shadow':text+='\nfunc java_method_shoot_1(_args: Array = []) -> Variant:\n\treturn null\n'
                else:
                    children[1]['generated_binding'].pop('completion_transport')
                    children[1]['generated_binding']['return_type']='void'
                    text=text.replace('func java_invoke_shoot__int_BulletHandler_Runnable(_args: Array = []) -> Variant:', 'func java_invoke_shoot__int_BulletHandler_Runnable(_args: Array = []) -> void:',1)
                text=text.replace(metadata_line,'const '+CONTAINER+' := '+json.dumps(metadata))
                (root/RESOURCE.removeprefix('res://')).write_text(text,encoding='utf8')
                self.assertTrue(validate_generated_bindings(root,selected)['errors'])

    def test_actual_child_and_validated_base_bindings(self):
        self.assertEqual(validate_generated_bindings(PROJECT,registry()),{'errors':[],'validated_methods':3})

    def test_registration_uses_exact_verified_own_bindings(self):
        from register_c08_shoot_spread_actual import records
        symbols,_,ledger=records()
        for index,suffix in enumerate(['circle','shoot']):
            self.assertEqual(symbols['source_shoot_spread_actual.'+suffix]['generated_binding'],binding_record(index)['generated_binding'])
        selected=registry();selected['symbols'].pop('circle');selected['symbols'].pop('shoot');selected['symbols'].update(symbols)
        self.assertEqual(validate_generated_bindings(PROJECT,selected),{'errors':[],'validated_methods':3})
        self.assertEqual(ledger['source_method_credit'],2)
        self.assertEqual(ledger['planned_source_method_credit'],2)

    def test_dependency_container_fields_and_dispatch_cannot_be_forged(self):
        for mutation in ['missing_base','bad_base_binding','container','base_resource','inherited_field','legacy_override','constructor']:
            selected=registry();binding=selected['symbols']['shoot']['generated_binding']
            if mutation=='missing_base':del selected['symbols'][BASE_KEY]
            elif mutation=='bad_base_binding':selected['symbols'][BASE_KEY]['generated_binding']['method']='java_method_shoot_0'
            elif mutation=='container':binding['metadata_container']='JAVA_NAME'
            elif mutation=='base_resource':binding['base_resource']=RESOURCE
            elif mutation=='inherited_field':binding['inherited_fields']['shots']='float'
            elif mutation=='legacy_override':binding['method']='java_method_shoot_1'
            else:binding['constructor']['source_overloads'].pop()
            with self.subTest(mutation=mutation):self.assertTrue(validate_generated_bindings(PROJECT,selected)['errors'])

    def test_own_metadata_and_actual_extends_are_required(self):
        original=(PROJECT/RESOURCE.removeprefix('res://')).read_text(encoding='utf8')
        for mutation in ['identity','extends','missing_key','inherited_constant','duplicate_container','base_declaration']:
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary)
                for relative in [RESOURCE.removeprefix('res://'),BASE.removeprefix('res://'),'src/runtime/JavaCompletion.gd']:
                    p=root/relative;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(PROJECT/relative,p)
                text=original
                if mutation=='identity':text=text.replace('"JAVA_NAME": "ShootSpread"','"JAVA_NAME": "ShootPattern"',1)
                elif mutation=='extends':text=text.replace('extends "'+BASE+'"','extends RefCounted',1)
                elif mutation=='missing_key':text=text.replace('"JAVA_EXTENDS": "ShootPattern", ','',1)
                elif mutation=='inherited_constant':text+='\nconst JAVA_NAME := "ShootSpread"\n'
                elif mutation=='duplicate_container':text+='\n'+next(line for line in original.splitlines() if line.startswith('const '+CONTAINER+' := '))+'\n'
                else:
                    p=root/BASE.removeprefix('res://');p.write_text(p.read_text().replace('func java_invoke_shoot__int_BulletHandler_Runnable(', 'func changed_base_entry(',1))
                (root/RESOURCE.removeprefix('res://')).write_text(text,encoding='utf8')
                self.assertTrue(validate_generated_bindings(root,registry())['errors'])


if __name__=='__main__':unittest.main()

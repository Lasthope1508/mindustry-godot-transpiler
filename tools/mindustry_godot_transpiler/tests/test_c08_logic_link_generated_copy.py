"""N3016: actual required-constructor LogicLink and lexical-base copy."""
import copy
import hashlib
import json
import shutil
import socket
import subprocess
import tempfile
import unittest
from pathlib import Path
from mindustry_port.emitter import emit_gdscript_classes

ROOT=Path(__file__).resolve().parents[3]
G=ROOT/'godot-mindustry/src/generated'
JAVA=ROOT/'mindustry-upstream/core/src/mindustry/world/blocks/logic/LogicBlock.java'
RELATIVE='mindustry/world/blocks/logic/LogicBlock/LogicLink.gd'
FLAGS=set('resource_present source_nested_identity required_constructor_abi constructor_assignment fresh_caches copy_abi distinct_copy copied_fields copy_fresh_caches source_unchanged mutation_independent copies_independent current_fields_observed null_name unicode_name int32_extremes derived_returns_lexical_base no_outer_resource_dependency inspection_source_valid_arguments registry_qualified_lookup matches'.split())
FIELDS={'valid':'bool','x':'int','y':'int','name':'Variant','lastBuild':'Variant','logicVar':'Variant'}


def emit(root,text=None):
    source=root/'source/mindustry/world/blocks/logic/LogicBlock.java'
    source.parent.mkdir(parents=True)
    source.write_text(JAVA.read_text(encoding='utf8') if text is None else text,encoding='utf8')
    output=root/'generated/classes'
    return output,emit_gdscript_classes(root/'source',output)


class LogicLinkGeneratedCopyTests(unittest.TestCase):
    def test_registration_and_one_method_credit(self):
        ledger=json.loads((G/'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertTrue('N3016' in ledger,'RED: N3016 source-backed LogicLink copy is not registered')
        self.assertEqual(ledger['N3016']['source_method_credit'],1)
        registry=json.loads((G/'source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        row=registry['source_logic_link_copy.generated_receiver']
        self.assertEqual(row['source_method_credit'],1)
        binding=row['generated_binding']
        self.assertEqual(binding['fields'],FIELDS)
        self.assertFalse(binding['implicit_noarg_constructor'])
        self.assertEqual(binding['constructor']['kind'],'required')
        self.assertEqual([p['name'] for p in binding['constructor']['parameters']],['x','y','name','valid'])

    def test_emitted_required_constructor_and_lexical_base_copy(self):
        with tempfile.TemporaryDirectory() as temporary:
            out,result=emit(Path(temporary))
            self.assertEqual(result['failures'],[])
            self.assertEqual(result['emitted_file_count'],2)
            self.assertIn(RELATIVE,result['files'])
            text=(out/RELATIVE).read_text(encoding='utf8')
            self.assertIn('func _init(x: int, y: int, name: Variant, valid: bool):',text)
            self.assertIn('return load("res://src/generated/classes/'+RELATIVE+'").new(x, y, name, valid)',text)
            self.assertNotIn('get_script().new',text)
            self.assertNotIn('preload(',text)
            self.assertNotIn('LogicBlock.gd',text)
            self.assertIn('func java_method_trySet_0(_args: Array = []) -> Variant:\n\treturn null',text)
            self.assertEqual((out/'mindustry/world/blocks/logic/LogicBlock.gd').read_text(encoding='utf8'),(G/'classes/mindustry/world/blocks/logic/LogicBlock.gd').read_text(encoding='utf8'))

    def test_source_drift_rejected_and_comments_idempotent(self):
        source=JAVA.read_text(encoding='utf8')
        mutations=[('public static class LogicLink{','final public static class LogicLink{'),
                   ('public int x, y;','public long x, y;'),
                   ('public LogicLink(int x, int y, String name, boolean valid){','public LogicLink(int x, int y, String name){'),
                   ('this.x = x;','this.x = y;'),('this.valid = valid;','this.valid = false;'),
                   ('return new LogicLink(x, y, name, valid);','return this;'),
                   ('logicVar.setconst(value);','logicVar.setobj(value);'),
                   ('package mindustry.world.blocks.logic;','package other.logic;')]
        for old,new in mutations:
            with self.subTest(new=new),tempfile.TemporaryDirectory() as temporary:
                self.assertIn(old,source)
                with self.assertRaisesRegex(ValueError,'LogicLink'):
                    emit(Path(temporary),source.replace(old,new,1))
                self.assertFalse((Path(temporary)/'generated/classes'/RELATIVE).exists())
        with tempfile.TemporaryDirectory() as a,tempfile.TemporaryDirectory() as b:
            left,_=emit(Path(a));right,_=emit(Path(b),'// unchanged semantics\n'+source.replace('this.x = x;','this.x /* source */ = x;'))
            self.assertEqual((left/RELATIVE).read_bytes(),(right/RELATIVE).read_bytes())

    def test_required_constructor_catalog_rejects_default_or_signature_drift(self):
        from mindustry_port.generated_bindings import validate_generated_bindings
        from register_c08_logic_link_generated_copy import method_symbol
        record=method_symbol()
        self.assertEqual(validate_generated_bindings(ROOT/'godot-mindustry',{'symbols':{'selected':record}})['errors'],[])
        for key,value in [('kind','implicit'),('source_index',1),('parameters',[])]:
            with self.subTest(key=key):
                changed=copy.deepcopy(record);changed['generated_binding']['constructor'][key]=value
                self.assertTrue(validate_generated_bindings(ROOT/'godot-mindustry',{'symbols':{'selected':changed}})['errors'])
        source=(G/'classes'/RELATIVE).read_text(encoding='utf8')
        for text in [source.replace('valid: bool):','valid: bool = false):'),source.replace('name: Variant, valid: bool','label: Variant, valid: bool')]:
            with tempfile.TemporaryDirectory() as temporary:
                path=Path(temporary)/'src/generated/classes'/RELATIVE;path.parent.mkdir(parents=True);path.write_text(text,encoding='utf8')
                self.assertTrue(validate_generated_bindings(Path(temporary),{'symbols':{'selected':record}})['errors'])

    def test_native_exact_complete_flags(self):
        engine=shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(engine)
        with socket.socket() as sock:sock.bind(('127.0.0.1',7777))
        p=subprocess.run([engine,'--headless','--path',str(ROOT/'godot-mindustry'),'--scene','tools/runtime_proofs/C08LogicLinkGeneratedCopyProof.tscn','--quit-after','300'],capture_output=True,text=True,encoding='utf8',errors='replace',timeout=180)
        output=p.stdout+p.stderr
        self.assertNotIn('ERROR:',output)
        rows=[json.loads(x.split(' ',1)[1]) for x in p.stdout.splitlines() if x.startswith('C_08_LOGIC_LINK_GENERATED_COPY_PROOF ')]
        self.assertEqual(len(rows),1,output)
        self.assertEqual(set(rows[0]),FLAGS)
        self.assertEqual(p.returncode,0,output)
        self.assertTrue(all(v is True for v in rows[0].values()),rows[0])

"""Remove only the additive value ABI before historical full-byte assertions.

The old baseline hashes remain unchanged. New value ABI behavior and metadata
are independently tested by test_generated_value_binding and native proofs.
"""
import json
import re


def without_lvar_value_abi(case, text):
    expected = {
        'JAVA_QUALIFIED_NAME': 'mindustry.logic.LVar',
        'JAVA_ENCLOSING_TYPE': '',
        'JAVA_RESOLVED_SIGNATURES': [
            {'method': 'java_invoke_obj__', 'resolved_parameter_types': [],
             'source_descriptor': 'mindustry.logic.LVar.obj()'},
            {'method': 'java_invoke_num__', 'resolved_parameter_types': [],
             'source_descriptor': 'mindustry.logic.LVar.num()'},
        ],
    }
    for name, value in expected.items():
        pattern = r'^const ' + name + r' := (.*)\n'
        declarations = re.findall(pattern, text, re.M)
        case.assertEqual(len(declarations), 1)
        case.assertEqual(json.loads(declarations[0]), value)
        text, count = re.subn(pattern, '', text, flags=re.M)
        case.assertEqual(count, 1)
    for name in ['obj', 'num']:
        declaration = 'func java_invoke_' + name + '__(_args: Array = []) -> Variant:'
        pattern = r'^' + re.escape(declaration) + r'\n(?:[\t ].*\n|\n)*'
        text, count = re.subn(pattern, '', text, flags=re.M)
        case.assertEqual(count, 1)
    return text

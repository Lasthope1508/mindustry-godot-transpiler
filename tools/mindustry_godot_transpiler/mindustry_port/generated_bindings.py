"""Positive source/ABI linkage for explicitly declared generated receivers.

This validates emitted syntax and metadata, not Godot parseability or behavior.
Actual reflection and per-method runtime proof are separate acceptance gates.
Historical generated_owner records without generated_binding gain no claim.
"""
import json
import re
from pathlib import Path
from .java_signatures import selected_virtual_signature, selected_virtual_class_contract


def _code_without_strings_or_comments(text: str) -> str:
    # Preserve line layout and indentation, but never discover a declaration
    # inside a quoted string (including multiline strings) or a comment.
    pattern = r'"""[\s\S]*?"""|\x27\x27\x27[\s\S]*?\x27\x27\x27|"(?:\\.|[^"\\\n])*"|\x27(?:\\.|[^\x27\\\n])*\x27|#[^\n]*'
    return re.sub(pattern, lambda match: ''.join('\n' if c == '\n' else ' ' for c in match.group()), text)


def validate_generated_bindings(godot_root: Path, registry: dict) -> dict:
    root = Path(godot_root).resolve()
    errors = []
    identities = set()
    validated = 0
    for symbol, record in registry.get('symbols', {}).items():
        if not isinstance(record, dict) or 'generated_binding' not in record:
            continue
        try:
            binding = record['generated_binding']
            if not isinstance(binding, dict):
                raise ValueError('generated_binding must be an object')
            resource = binding['resource']
            if not isinstance(resource, str) or not resource.startswith('res://src/generated/classes/') or '\\' in resource:
                raise ValueError('binding requires a canonical generated resource path')
            relative = resource.removeprefix('res://')
            if '..' in Path(relative).parts:
                raise ValueError('resource path cannot escape the project')
            path = (root / relative).resolve()
            if not path.is_relative_to(root):
                raise ValueError('resource resolves outside the project')
            text = path.read_text(encoding='utf8')
            code = _code_without_strings_or_comments(text)
            def constant(name):
                if len(re.findall(r'^const ' + re.escape(name) + r' := ', code, re.M)) != 1:
                    raise ValueError('source identity constant is not a top-level declaration: ' + name)
                lines = re.findall(r'^const ' + re.escape(name) + r' := (.*)$', text, re.M)
                if len(lines) != 1:
                    raise ValueError('missing or duplicate source identity constant: ' + name)
                # Constants are canonical one-line JSON emitted by this tool.
                return json.loads(lines[0])
            qualified = constant('JAVA_QUALIFIED_NAME')
            enclosing = constant('JAVA_ENCLOSING_TYPE')
            dispatch = binding.get('dispatch_kind', 'indexed_wrapper')
            if not isinstance(qualified, str) or not isinstance(enclosing, str):
                raise ValueError('Java qualified/enclosing identity must be strings')
            if qualified != binding['java_qualified_name'] or enclosing != binding['java_enclosing_type']:
                raise ValueError('qualified/enclosing Java source identity mismatch')
            if dispatch == 'java_signature_virtual' and enclosing == '':
                if constant('JAVA_KIND') != 'class' or qualified != constant('JAVA_PACKAGE') + '.' + constant('JAVA_NAME'):
                    raise ValueError('top-level Java leaf/package identity mismatch')
            elif not enclosing.startswith(constant('JAVA_PACKAGE') + '.') or qualified != enclosing + '.' + constant('JAVA_NAME'):
                raise ValueError('nested Java leaf/package identity mismatch')
            index = binding['source_index']
            methods = constant('JAVA_METHODS')
            if type(index) is not int or not 0 <= index < len(methods):
                raise ValueError('source method index out of range')
            source_method = methods[index]
            if source_method['name'] != binding['source_method']:
                raise ValueError('source method name/index mismatch')
            if source_method['parameters'] != binding['source_params']:
                raise ValueError('source parameter signature mismatch')
            source_return = source_method.get('return_type') or 'void'
            if source_return != binding['source_return_type']:
                raise ValueError('source return signature mismatch')
            method = binding['method']
            if dispatch == 'java_signature_virtual':
                # Closed source-qualified signatures; a caller cannot choose an
                # arbitrary wrapper name or reinterpret local AST indices as ABI.
                signature = selected_virtual_signature(qualified, source_method)
                contract = selected_virtual_class_contract(qualified)
                signatures = [selected_virtual_signature(qualified, methods[i]) for i in contract['indices']]
                if (binding.get('resolved_signature') != signature or method != signature['method']
                    or constant('JAVA_RESOLVED_SIGNATURES') != signatures
                    or index not in contract['indices'] or resource != contract['resource']
                    or source_method.get('modifiers') != binding.get('source_modifiers')
                    or source_method.get('modifiers') != contract['modifiers']
                    or constant('JAVA_KIND') != contract['kind']):
                    raise ValueError('source-qualified virtual signature mismatch')
            elif dispatch != 'indexed_wrapper':
                raise ValueError('unsupported generated dispatch kind')
            elif method != 'java_method_' + source_method['name'] + '_' + str(index):
                raise ValueError('source wrapper identity mismatch')
            owner = qualified.removeprefix(constant('JAVA_PACKAGE') + '.') + '.' + method
            if record.get('godot_owner') != owner or record.get('generated_owner') != owner:
                raise ValueError('canonical/generated owner is disconnected from the source-qualified wrapper')
            static = 'static' in source_method.get('modifiers', [])
            if binding['static'] is not static:
                raise ValueError('static/instance source signature mismatch')
            result = binding['return_type']
            expected_result = {'void': 'void', 'boolean': 'bool', 'float': 'float', 'double': 'float', 'int': 'int', 'long': 'int'}.get(source_return, 'Variant')
            if 'completion_transport' in binding:
                # Explicit source control flow is distinct from a typed void
                # facade. This selected mode supports source void only; normal
                # values require a separately specified/verified ABI.
                transport = binding['completion_transport']
                if source_return != 'void' or transport != {
                    'resource': 'res://src/runtime/JavaCompletion.gd',
                    'normal': 'NORMAL_VOID', 'abrupt': 'THROW',
                } or not (root / 'src/runtime/JavaCompletion.gd').is_file():
                    raise ValueError('invalid explicit source void completion transport')
                expected_result = 'Variant'
            if result != expected_result:
                raise ValueError('generated return ABI does not represent source return')
            prefix = 'static ' if static else ''
            declaration = prefix + 'func ' + method + '(_args: Array = []) -> ' + result + ':'
            if len(re.findall(r'^' + re.escape(declaration) + r'$', code, re.M)) != 1:
                raise ValueError('missing or mismatched top-level generated method signature')
            body = re.search(r'^' + re.escape(declaration) + r'\n((?:[\t ].*\n|\n)*)', code, re.M)
            if body is None or body.group(1).strip() in ('', 'return null', 'pass'):
                raise ValueError('selected generated method remains an unimplemented stub')
            expected_fields = binding['fields']
            actual_fields = dict(re.findall(r'^var (\w+): (\w+) = ', code, re.M))
            if expected_fields != actual_fields:
                raise ValueError('generated source field ABI mismatch')
            source_fields = {field['name']: field['type'] for field in constant('JAVA_FIELDS')}
            primitive_types = {'float':'float','double':'float','int':'int','boolean':'bool'}
            references = binding.get('reference_field_types', {})
            if not isinstance(references, dict) or any(
                kind in {*primitive_types, 'long', 'byte', 'short', 'char'} or kind not in source_fields.values() or storage != 'Object'
                for kind, storage in references.items()
            ):
                raise ValueError('invalid source reference field mapping')
            if set(source_fields) != set(actual_fields) or any(actual_fields[name] != primitive_types.get(kind,references.get(kind,'Variant')) for name,kind in source_fields.items()):
                raise ValueError('generated fields do not represent source field declarations')
            if binding['implicit_noarg_constructor'] is True:
                if dispatch == 'java_signature_virtual' and constant('JAVA_KIND') == 'interface':
                    raise ValueError('source interface has no implicit constructor')
                if constant('JAVA_CONSTRUCTORS') != [] or re.search(r'^func _init\(', code, re.M):
                    raise ValueError('selected implicit source constructor mismatch')
            elif binding['implicit_noarg_constructor'] is False:
                constructor = binding['constructor']
                constructors = constant('JAVA_CONSTRUCTORS')
                if constructor['kind'] == 'interface_abstract':
                    if (dispatch != 'java_signature_virtual' or constant('JAVA_KIND') != 'interface'
                        or constructors != [] or re.search(r'^func _init\(', code, re.M)
                        or len(re.findall(r'^@abstract\nextends RefCounted$', code, re.M)) != 1):
                        raise ValueError('selected abstract source interface allocation mismatch')
                    abstract_indices = [i for i, entry in enumerate(methods)
                                        if 'default' not in entry.get('modifiers', [])]
                    if constructor.get('abstract_source_indices') != abstract_indices or not abstract_indices:
                        raise ValueError('abstract source method declaration indices mismatch')
                    for abstract_index in abstract_indices:
                        entry = methods[abstract_index]
                        abstract_method = selected_virtual_signature(qualified, entry)['method']
                        abstract_declaration = '@abstract\nfunc ' + abstract_method + '(_args: Array = []) -> Variant'
                        if (entry.get('modifiers') != [] or
                            len(re.findall(r'^' + re.escape(abstract_declaration) + r'$', code, re.M)) != 1):
                            raise ValueError('missing source abstract virtual declaration')
                elif dispatch == 'java_signature_virtual':
                    raise ValueError('source interface requires abstract allocation contract')
                elif constructor['kind'] == 'source_overloads_array':
                    # Keep the complete source signatures, order and visibility;
                    # do not invent default parameters to emulate overloads.
                    if (len(constructors) < 2 or constructor.get('source_overloads') != constructors
                        or any(c.get('name') != constant('JAVA_NAME') or
                               any(p.get('varargs') for p in c['parameters']) for c in constructors)
                        or len({len(c['parameters']) for c in constructors}) != len(constructors)
                        or len(re.findall(r'^func _init\(_args: Array = \[\]\):$', code, re.M)) != 1):
                        raise ValueError('selected source constructor overload binding mismatch')
                elif constructor['kind'] != 'required' or type(constructor['source_index']) is not int or constructor['source_index'] != 0 or len(constructors) != 1:
                    raise ValueError('selected required source constructor mismatch')
                else:
                    parameters = constructors[0]['parameters']
                    if parameters != constructor['parameters']:
                        raise ValueError('source constructor parameter signature mismatch')
                    constructor_types = dict(primitive_types, long='int')
                    signature = ', '.join(p['name'] + ': ' + constructor_types.get(p['type'], 'Variant') for p in parameters)
                    if len(re.findall(r'^func _init\(' + re.escape(signature) + r'\):$', code, re.M)) != 1:
                        raise ValueError('required generated constructor has wrong names/types/defaults')
            else:
                raise ValueError('constructor allocation mode must be an explicit boolean')
            identity = (qualified, source_method['name'], index)
            if identity in identities:
                raise ValueError('duplicate source-qualified generated method binding')
            identities.add(identity)
            validated += 1
        except (KeyError, TypeError, ValueError, OSError, IndexError) as error:
            errors.append(f'symbol {symbol}: {error}')
    return {'errors': errors, 'validated_methods': validated}

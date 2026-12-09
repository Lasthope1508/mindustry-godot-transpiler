"""ContentParser.parser(ContentType, Func) (N2649, single).

ContentParser.parser(ContentType, Func)
(core/src/mindustry/mod/ContentParser.java) is the single method of N2649 (batch C8-34,
C8-29 SLOT-C3, Tier C, the ContentParser.parser factory single):
    private <T extends Content> TypeParser<T> parser(ContentType type, Func<String, T> constructor){
        return (mod, name, value) -> {
            T item;
            if(allowPatching && locate(type, name) != null){
                item = (T)locate(type, name);
                readBundle(type, name, value);
            }else{
                readBundle(type, name, value);
                item = constructor.get(mod + "-" + name);
            }
            currentContent = item;
            read(() -> readFields(item, value));
            return item;
        };
    }
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/ContentParser.java'
PROOF = '/root/C08ContentParserParserProof'
OWNER = 'SourceContentParserState.source_content_parser_parser_state'
TESTS = ['test_c08_content_parser_parser_registration', 'test_all_c08_content_parser_parser_input_evidence_is_exact', 'test_content_parser_parser_state', 'test_reference_graph_and_actual_c08_content_parser_parser']
# The slice sources the N2649 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/ContentParser.java',
]
EXACT_EXPRS = ['    private <T extends Content> TypeParser<T> parser(ContentType type, Func<String, T> constructor){', '        return (mod, name, value) -> {', '            if(allowPatching && locate(type, name) != null){', '                item = constructor.get(mod + "-" + name);', '            currentContent = item;', '            read(() -> readFields(item, value));', '            return item;', 'public class ContentParser{']
JAVA_METHOD = 'ContentParser.parser(ContentType, Func)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['ContentParser.parser(ContentType, Func) Windows Godot proof -- debt in GOAL.md section 5: the N2649 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.parser(ContentType, Func) is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `ContentParser.parser(ContentType, Func)` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_content_parser_parser_state` symbols before this slice. No GD function creates this parser yet.', 'Frame decision (main-thread accepted, factory frame): GD ports the factory act of CREATING a parser -- the returned dict binds the ContentType name and the constructor name. The lambda body (locate/readBundle/construct/readFields) is an anonymous method with no own jm; it belongs to the ContentParser C pool for later batches and is NOT ported in this slice.', 'The constructor Func arrives as its precomputed name (e.g. "Item"); GD never calls it, and the ContentType arrives as its precomputed name (e.g. "item"). No live content object is read.', 'NOT taken in this slice: the lambda callees locate/readBundle/read/readFields are separate ContentParser methods with their own jm -- they are NOT ported as part of parser(). The parser() factory is private and only used internally by ContentParser parse methods; the returned TypeParser is recorded as a binding descriptor, not executed.']


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'type_name': a('String', "ContentType type", "The ContentType of the content the parser creates, precomputed as its name (ContentParser.java:923)."),
        'constructor_name': a('String', "Func<String, T> constructor", "The constructor Func, precomputed as its name -- GD never calls it (ContentParser.java:923).")
    }
    method_outputs = {
        'parser': a('Dictionary', "        return (mod, name, value) -> {", "The created TypeParser binding: content_type + constructor (ContentParser.java:924).")
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2649', OWNER, 'source_content_parser_parser', JAVA_FILE, 'mindustry.mod.ContentParser', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentParser.parser() state from core/src/mindustry/mod/ContentParser.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentParser.parser() state from core/src/mindustry/mod/ContentParser.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2649', {})
    source_symbols.upsert_source_slice(GODOT, 'N2649', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.ContentParser'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()

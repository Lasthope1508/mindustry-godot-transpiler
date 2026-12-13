"""ContentParser.find(ContentType, String) register (N2745, bundled).

ContentParser.find(ContentType, String) (core/src/mindustry/mod/ContentParser.java) is one of the six bundled methods of N2745
(batch C8-53 slice 5/5, research C8-36 SLOT-B10, Tier B, CANONICAL-ONLY).
Frame: lookup-result descriptor keyed by queried name; vanilla name first, mod-name fallback only when first is null and currentMod is non-null, exact Java IllegalArgumentException message built in GD when both miss.

NOT a twin-register: java_method `ContentParser.find(ContentType, String)` is 0-hit in the ledger
(exact, shorthand and raw-type forms) and every distinctive body line is
0-hit as a full exact_expr line, so the decl+body pair is clean. The
registry has 0 `source_content_parser_find_state` symbols before this slice.

Bundled-slice note: this script registers ONLY ContentParser.find(ContentType, String). The other
methods of N2745 have their own register scripts and merge into the SAME
N2745 ledger entry (combined java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N1999 precedent); the merge is idempotent and
order preserving, so the scripts run in draft order. CANONICAL-ONLY: no
java_source is under /type/, so NO mirror contract is created in the type
JSONs for this bundle. Stem follows the SourceContentParserState home
convention (source_ prefix, _state suffix), not the bare draft stem.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/ContentParser.java'
JAVA_CLASS = 'mindustry.mod.ContentParser'
PROOF = '/root/C08ContentParserFindProof'
OWNER = 'SourceContentParserState.source_content_parser_find_state'
PREFIX = 'source_content_parser_find_state'
TESTS = ['test_c08_content_parser_find_registration', 'test_all_c08_content_parser_find_input_evidence_is_exact', 'test_content_parser_find_state', 'test_reference_graph_and_actual_c08_content_parser_find']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['    private <T extends Content> T find(ContentType type, String name){', '        Content c = Vars.content.getByName(type, name);', '        if(c == null && currentMod != null) c = Vars.content.getByName(type, currentMod.name + "-" + name);', '        if(c == null) throw new IllegalArgumentException("No " + type + " found with name \'" + name + "\'");', '        return (T)c;']
JAVA_METHOD = 'ContentParser.find(ContentType, String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.find(ContentType, String) Windows Godot proof -- debt in GOAL.md section 5: the N2745 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.find(ContentType, String) is CLEAN, verified at HEAD aa43ddc3: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line, so the decl+body pair is clean. Registry stem source_content_parser_find_state 0-hit before this slice. No twin-register needed.', 'Frame: lookup-result descriptor keyed by queried name; vanilla name first, mod-name fallback only when first is null and currentMod is non-null, exact Java IllegalArgumentException message built in GD when both miss (research C8-36 SLOT-B10 descriptor-frame).', 'The other methods of the N2745 bundle (ContentParser.find(ContentType, String), ContentParser.locate(ContentType, String), ContentParser.locateAny(String), ContentParser.attempt(Runnable), ContentParser.finishParsing(), ContentParser.checkInit()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ContentParser.find(ContentType, String).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2745.', 'Stem source_content_parser_find_state follows the SourceContentParserState home convention (source_ prefix, _state suffix), not the bare draft stem.']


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
        'type_name': a('String', '    private <T extends Content> T find(ContentType type, String name){', 'ContentType enum name; its Java toString in the throw message.'),
        'name': a('String', '    private <T extends Content> T find(ContentType type, String name){', 'Queried content name.'),
        'current_mod_name': a('Variant', '        if(c == null && currentMod != null) c = Vars.content.getByName(type, currentMod.name + "-" + name);', 'currentMod.name, or null when no mod is parsing.'),
        'lookup': a('Dictionary', '        Content c = Vars.content.getByName(type, name);', 'Precomputed getByName results keyed by queried name; missing or null means not found.'),
    }
    method_outputs = {
        'content': a('Variant', '        return (T)c;', 'Found content descriptor, identity preserved, or null on the throw leg.'),
        'error': a('Variant', '        if(c == null) throw new IllegalArgumentException("No " + type + " found with name \'" + name + "\'");', 'Exact Java throw message, or null when found.'),
        'queried_names': a('Array', '        if(c == null && currentMod != null) c = Vars.content.getByName(type, currentMod.name + "-" + name);', 'Names queried in Java order; fallback only on first miss with a mod.'),
    }
    return method_inputs, method_outputs


def verify():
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
        ('N2745', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2745', {})
    source_symbols.upsert_source_slice(GODOT, 'N2745', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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

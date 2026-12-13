"""ContentParser.resolveController(String) register (N2759, bundled).

ContentParser.resolveController(String) (core/src/mindustry/mod/ContentParser.java) is one of the six bundled methods of N2759 (batch C8-56, research C8-37 SLOT-B2, Tier B, CANONICAL-ONLY).
Frame (draft C8-37 SLOT-B2): the resolve(type, FlyingAI.class) result arrives as a precomputed class descriptor; GD delegates to the supply sibling of this same slot and returns its provider as the controller::get descriptor, with a resolve op pinning the FlyingAI default class. resolve() itself is not ported here.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw-type forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the class line is decl-share only. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/ContentParser.java.

Bundled-slice note: this script registers ONLY ContentParser.resolveController(String). The other five methods of N2759 have their own register scripts and merge into the SAME N2759 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created in the type JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/ContentParser.java'
PROOF = '/root/C08ContentParserResolveControllerProof'
OWNER = 'SourceContentParserState.source_content_parser_resolve_controller_state'
TESTS = ['test_c08_content_parser_resolve_controller_registration', 'test_all_c08_content_parser_resolve_controller_input_evidence_is_exact', 'test_content_parser_resolve_controller_state', 'test_reference_graph_and_actual_c08_content_parser_resolve_controller']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['public class ContentParser{', '    Prov<UnitController> resolveController(String type){', '        //this is used as a captured value to avoid parsing it multiple times', '        var controller = supply(resolve(type, FlyingAI.class));', '        return controller::get;', '    }']
JAVA_METHOD = 'ContentParser.resolveController(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.resolveController(String) Windows Godot proof -- debt in GOAL.md section 5: the N2759 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.resolveController(String) is CLEAN, verified at HEAD d34b8e9a: java_method is 0-hit in the ledger (exact, shorthand and raw-type forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the class line is decl-share only. No twin-register needed.', 'Frame (C8-37 SLOT-B2): the resolve(type, FlyingAI.class) result arrives as a precomputed class descriptor; GD delegates to the supply sibling of this same slot and returns its provider as the controller::get descriptor, with a resolve op pinning the FlyingAI default class. resolve() itself is not ported here.', 'The other methods of the N2759 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ContentParser.resolveController(String).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2759.', 'Anonymous Json resolveClass/newInstance and ContentParser.make(Class<T>) at 1185 are NOT in this slot (inner anonymous / separate overload, frame riêng).']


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
        'type': a('String', '    Prov<UnitController> resolveController(String type){', 'The controller type name to resolve.'),
        'resolved': a('Dictionary', '        var controller = supply(resolve(type, FlyingAI.class));', 'The precomputed resolve(type, FlyingAI.class) class descriptor {type_name, constructor_found, instance, instance_throws} fed to the supply sibling.'),
    }
    method_outputs = {
        'controller': a('Variant', '        return controller::get;', 'The controller::get provider descriptor from the supply sibling, null on throw.'),
        'throws': a('bool', '        var controller = supply(resolve(type, FlyingAI.class));', 'True when the supply sibling constructor lookup throws.'),
        'ops': a('Array', '        var controller = supply(resolve(type, FlyingAI.class));', 'Resolve descriptor op (FlyingAI default) followed by the supply sibling ops.'),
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
        ('N2759', OWNER, 'source_content_parser_resolve_controller_state', JAVA_FILE, 'mindustry.mod.ContentParser', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentParser.resolveController(String) state from ContentParser.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentParser.resolveController(String) state from ContentParser.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2759', {})
    source_symbols.upsert_source_slice(GODOT, 'N2759', dict(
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

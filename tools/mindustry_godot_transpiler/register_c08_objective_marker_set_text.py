"""MapObjectives.ObjectiveMarker.setText(String, boolean) (N2850, bundled).

MapObjectives.ObjectiveMarker.setText(String, boolean) is one of the four methods of
N2850 (research C8-40 SLOT-B22, Tier B,
canonical-only -- no /type/ source in this
bundle, nothing mirrors into the type JSONs).

Frame (research C8-40 SLOT-B22): entity-descriptor confirmed by main thread at numbering N2850 (B10/B11 presentation-descriptor precedent N2827/N2828, slot kept not withdrawn to C11); build(Table) ports only the UI descriptor creation behavior, not live UI callee bodies; no F1-F6, no twin-register.

FREE-check 6 steps at HEAD 2ae438d7 (2026-12-18): java_method full-form + prefix + bare shorthand 0-hit (setText/setTexture hits are subclass ShapeText/Text/Texture/Quad overrides N2721/N2769, not the base ObjectiveMarker methods); base decl lines with empty body {} are 0-hit in ledger exact_exprs (subclass decls end with { and are owned, decl+body pair differs, not a twin); BlockOption/LogicFilter distinctive body lines 0-hit; registry stem_state 0-hit; planned files absent; GD symbol 0-hit; N2850 free. No twin.

Bundled-slice note: the four N2850 methods (MapObjectives.ObjectiveMarker.setText(String, boolean), MapObjectives.ObjectiveMarker.setTexture(Object), FilterOption.BlockOption.build(Table), LogicFilter.build(Table)) have their own register scripts merging into the SAME N2850 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.

GD homes per draft stems: ObjectiveMarker setText/setTexture in SourceMapObjectivesState.gd between control and typeName (Java order), BlockOption.build in SourceGenerateFilterState.gd between SliderOption.build and ToggleOption.build (Java order), LogicFilter anon-option build appended after ToggleOption.build. Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
PROOF = '/root/C08ObjectiveMarkerSetTextProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_objective_marker_set_text_state'
PREFIX = 'source_map_objectives_objective_marker_set_text_state'
TESTS = ['test_c08_objective_marker_set_text_registration', 'test_all_c08_objective_marker_set_text_input_evidence_is_exact', 'test_objective_marker_set_text_state', 'test_reference_graph_and_actual_c08_objective_marker_set_text']
SLICE_SOURCES = ['core/src/mindustry/game/MapObjectives.java']
EXACT_EXPRS = ['        public void setText(String text, boolean fetch){}']
JAVA_METHOD = 'MapObjectives.ObjectiveMarker.setText(String, boolean)'
JAVA_CLASS = 'mindustry.game.MapObjectives.ObjectiveMarker'
DEFERRED = ['MapObjectives.ObjectiveMarker.setText(String, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2850 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.ObjectiveMarker.setText(String, boolean) FREE-check 6 steps at HEAD 2ae438d7 (2026-12-18): java_method full-form + prefix + bare shorthand 0-hit (setText/setTexture hits are subclass ShapeText/Text/Texture/Quad overrides N2721/N2769, not the base ObjectiveMarker methods); base decl lines with empty body {} are 0-hit in ledger exact_exprs (subclass decls end with { and are owned, decl+body pair differs, not a twin); BlockOption/LogicFilter distinctive body lines 0-hit; registry stem_state 0-hit; planned files absent; GD symbol 0-hit; N2850 free. No twin.', 'Frame (research C8-40 SLOT-B22): entity-descriptor confirmed by main thread at numbering N2850 (B10/B11 presentation-descriptor precedent N2827/N2828, slot kept not withdrawn to C11); build(Table) ports only the UI descriptor creation behavior, not live UI callee bodies; no F1-F6, no twin-register.', "Bundled-slice note: the four N2850 methods (MapObjectives.ObjectiveMarker.setText(String, boolean), MapObjectives.ObjectiveMarker.setTexture(Object), FilterOption.BlockOption.build(Table), LogicFilter.build(Table)) have their own register scripts merging into the SAME N2850 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD homes per draft stems: ObjectiveMarker setText/setTexture in SourceMapObjectivesState.gd between control and typeName (Java order), BlockOption.build in SourceGenerateFilterState.gd between SliderOption.build and ToggleOption.build (Java order), LogicFilter anon-option build appended after ToggleOption.build. Canonical-only: no /type/ source, no mirror.', 'MapObjectives.ObjectiveMarker.setText(String, boolean) base body is empty in Java; GD returns the same marker identity with no calls, text/fetch ignored (null text included).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'marker': a('Dictionary', '        public void setText(String text, boolean fetch){}', 'Source-backed MapObjectives.ObjectiveMarker.setText(String, boolean) input marker.'),
        'text': a('Variant', '        public void setText(String text, boolean fetch){}', 'Source-backed MapObjectives.ObjectiveMarker.setText(String, boolean) input text.'),
        'fetch': a('bool', '        public void setText(String text, boolean fetch){}', 'Source-backed MapObjectives.ObjectiveMarker.setText(String, boolean) input fetch.'),
    }
    method_outputs = {
        'marker': a('Dictionary', '        public void setText(String text, boolean fetch){}', 'Source-backed MapObjectives.ObjectiveMarker.setText(String, boolean) output marker.'),
        'calls': a('Array', '        public void setText(String text, boolean fetch){}', 'Source-backed MapObjectives.ObjectiveMarker.setText(String, boolean) output calls.'),
        'changed': a('bool', '        public void setText(String text, boolean fetch){}', 'Source-backed MapObjectives.ObjectiveMarker.setText(String, boolean) output changed.'),
    }
    return method_inputs, method_outputs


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
    entries = [('N2850', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2850', {})
    source_symbols.upsert_source_slice(GODOT, 'N2850', dict(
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

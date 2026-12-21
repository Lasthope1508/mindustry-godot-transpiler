"""Maps.writeWaves(Seq<SpawnGroup>) register (N2873, bundled).

Maps.writeWaves(Seq<SpawnGroup>) is one of the four methods of N2873 (research C8-42 SLOT-B6, Tier B, canonical-only): GenerateFilter.copy(); LogicFilter.options(); Maps.writeWaves(Seq<SpawnGroup>); ContentAsset.compareTo(DataAsset).
Frame F2: SpawnGroup.write JSON precomputed per group; GD assembles array string and pins JsonIO op order (setWriter, array start, per-group object start/write/end, array end); null groups literal [], empty groups [] via ops, throw/null group leaves partial ops with no array end.
FREE-check at HEAD 10266174: java_method exact/prefix 0-hit for all four B6 methods, body literals free except twin/shared-owned lines (options decl/return/table.add N2642/N2643/N2850, compareTo decl N2621), registry stems and GD symbols 0-hit, planned files absent, N2873 free, ledger 2336 / registry 23188 before slice.
Bundled-slice note: four register scripts merge into the SAME N2873 ledger entry (combined fields joined with '; '); merge idempotent and order preserving.
Canonical-only: no /type/ in bundle java_source, no mirror contract.
GD home SourceMapsState, Java order within the home file.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Maps.java'
PROOF = '/root/C08MapsWriteWavesProof'
OWNER = 'SourceMapsState.source_maps_write_waves_state'
PREFIX = 'source_maps_write_waves_state'
TESTS = ['test_c08_maps_write_waves_registration', 'test_all_c08_maps_write_waves_input_evidence_is_exact', 'test_maps_write_waves_state', 'test_reference_graph_and_actual_c08_maps_write_waves']
SLICE_SOURCES = ['core/src/mindustry/maps/Maps.java']
EXACT_EXPRS = ['    public String writeWaves(Seq<SpawnGroup> groups){', '        if(groups == null) return "[]";', '        StringWriter buffer = new StringWriter();', '        JsonIO.json.setWriter(new JsonWriter(buffer));', '        JsonIO.json.writeArrayStart();', '        for(int i = 0; i < groups.size; i++){', '            JsonIO.json.writeObjectStart(SpawnGroup.class, SpawnGroup.class);', '            groups.get(i).write(JsonIO.json);', '            JsonIO.json.writeObjectEnd();', '        JsonIO.json.writeArrayEnd();', '        return buffer.toString();']
JAVA_METHOD = 'Maps.writeWaves(Seq<SpawnGroup>)'
JAVA_CLASS = 'mindustry.maps.Maps'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Maps.writeWaves(Seq<SpawnGroup>) Windows Godot proof -- debt in GOAL.md section 5: the N2873 proof runs headless on Linux here and waits for a Windows Godot run.', 'Frame/twin-register approved by Lasthope 2026-12-21 (research C8-42 SLOT-B6, Tier B, canonical-only).', 'Bundled-slice note: the four N2873 methods (GenerateFilter.copy(); LogicFilter.options(); Maps.writeWaves(Seq<SpawnGroup>); ContentAsset.compareTo(DataAsset)) have their own register scripts merging into the SAME N2873 ledger entry; merge idempotent and order preserving.', 'Canonical-only: bundle java_source (maps/filters, maps, mod/data) contains no /type/, so no merged contract is hand-added to the type JSONs.', 'Frame F2: SpawnGroup.write JSON precomputed per group; GD assembles array string and pins JsonIO op order (setWriter, array start, per-group object start/write/end, array end); null groups literal [], empty groups [] via ops, throw/null group leaves partial ops with no array end.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'groups_present': a('bool', '        if(groups == null) return "[]";', 'False returns literal [] with no JsonIO ops.'),
        'groups': a('Array', '        for(int i = 0; i < groups.size; i++){', 'Precomputed SpawnGroup JSON object strings; null element NPEs after object start.'),
        'throw_at': a('int', '            groups.get(i).write(JsonIO.json);', 'Index whose group write throws, -1 none.'),
        'error': a('String', '            groups.get(i).write(JsonIO.json);', 'Throw message for throw_at.'),
    }
    method_outputs = {
        'waves': a('Variant', '        return buffer.toString();', 'JSON array string, null on throw.'),
        'ops': a('Array', '        JsonIO.json.writeArrayStart();', 'JsonIO ops in Java order.'),
        'completed': a('bool', '        return buffer.toString();', 'False on group write throw / null group.'),
        'error': a('Variant', '            groups.get(i).write(JsonIO.json);', 'Error message or null.'),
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
    entries = [
        ('N2873', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2873', {})
    source_symbols.upsert_source_slice(GODOT, 'N2873', dict(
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

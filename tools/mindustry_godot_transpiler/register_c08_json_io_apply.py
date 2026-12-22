"""JsonIO.apply(Json) register (N2874, single method).

C8-42 SLOT-C1, Tier C, canonical-only -- io/ has no /type/ segment, no mirror contract.
Frame F2 JsonIO-string approved by Lasthope 2026-12-21: GD recreates the apply
frame semantics (element-type registration, serializer registration order,
filter class-tag loop with camelize after replace-all); arc Json callee
effects arrive as ordered ops descriptors.
Frame-only claim: exact_exprs are the 22 frame lines of apply (decl, both
setElementType lines, all 15 setSerializer opening lines, the class-tag loop).
Serializer bodies are NOT claimed here: they belong to N2862/N2863 (A2/A3),
N2868 (B1), N2869 (B2), N2870 (B3 ItemStack write) and the MapObjectives
serializer pair still waits in SLOT-C2. No owned line is re-claimed.
FREE-check at HEAD eae2f5f7: java_method JsonIO.apply( 0-hit (apply( hits are
other classes), all 22 frame literals 0-hit in exact_exprs, registry stem and
GD symbol 0-hit, planned test/register/proof files absent, N2874 free in
ledger/git log/GOAL.md/registry. No shorthand-ported GD function, no twin.
GD home SourceJsonIOState, Java order (after classTag, before serializers).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/JsonIO.java'
PROOF = '/root/C08JsonIOApplyProof'
OWNER = 'SourceJsonIOState.source_json_io_apply_state'
TESTS = ['test_c08_json_io_apply_registration', 'test_all_c08_json_io_apply_input_evidence_is_exact', 'test_json_io_apply_state', 'test_reference_graph_and_actual_c08_json_io_apply']
SLICE_SOURCES = ['core/src/mindustry/io/JsonIO.java']
EXACT_EXPRS = ['    static void apply(Json json){', '        json.setElementType(Rules.class, "spawns", SpawnGroup.class);', '        json.setElementType(Rules.class, "loadout", ItemStack.class);', '        json.setSerializer(MusicContainer.class, new Serializer<>(){', '        json.setSerializer(Color.class, new Serializer<>(){', '        json.setSerializer(Sector.class, new Serializer<>(){', '        json.setSerializer(SectorPreset.class, new Serializer<>(){', '        json.setSerializer(Liquid.class, new Serializer<>(){', '        json.setSerializer(Attribute.class, new Serializer<>(){', '        json.setSerializer(Item.class, new Serializer<>(){', '        json.setSerializer(Team.class, new Serializer<>(){', '        json.setSerializer(Block.class, new Serializer<>(){', '        json.setSerializer(Planet.class, new Serializer<>(){', '        json.setSerializer(Weather.class, new Serializer<>(){', '        json.setSerializer(UnitType.class, new Serializer<>(){', '        json.setSerializer(ItemStack.class, new Serializer<>(){', '        json.setSerializer(UnlockableContent.class, new Serializer<>(){', '        json.setSerializer(MapObjectives.class, new Serializer<>(){', '        //use short names for all filter types', '        for(var filter : Maps.allFilterTypes){', '            var i = filter.get();', '            json.addClassTag(Strings.camelize(i.getClass().getSimpleName().replace("Filter", "")), i.getClass());']
JAVA_METHOD = 'JsonIO.apply(Json)'
JAVA_CLASS = 'mindustry.io.JsonIO'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['JsonIO.apply(Json) Windows Godot proof -- debt in GOAL.md section 5: the N2874 proof runs headless on Linux here and waits for a Windows Godot run.', 'Frame F2 JsonIO-string approved by Lasthope 2026-12-21 (research C8-42 SLOT-C1): apply frame only; arc Json registration effects are ordered ops descriptors.', 'Serializer bodies inside apply are not claimed here: owned by N2862/N2863/N2868/N2869/N2870, MapObjectives serializer pair waits in SLOT-C2; only the 15 setSerializer opening lines are frame exact_exprs. Canonical-only: no mirror contract.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'json_present': a('bool', '    static void apply(Json json){', 'json descriptor presence; null throws on first setElementType.'),
        'filter_simple_names': a('Array', '        for(var filter : Maps.allFilterTypes){', 'Simple names of filter.get() instances in allFilterTypes order.'),
    }
    method_outputs = {
        'ops': a('Array', '        json.setElementType(Rules.class, "spawns", SpawnGroup.class);', 'Ordered element-type, serializer and class-tag ops.'),
        'element_types': a('Array', '        json.setElementType(Rules.class, "loadout", ItemStack.class);', 'Rules spawns/loadout element types in Java order.'),
        'serializers': a('Array', '        json.setSerializer(MusicContainer.class, new Serializer<>(){', '15 serializer types in registration order, MapObjectives last.'),
        'class_tags': a('Array', '            json.addClassTag(Strings.camelize(i.getClass().getSimpleName().replace("Filter", "")), i.getClass());', 'Camelize after replace-all Filter, per filter in order.'),
        'error': a('String', '    static void apply(Json json){', 'NullPointerException on null json, empty otherwise.'),
        'completed': a('bool', '        for(var filter : Maps.allFilterTypes){', 'True when the whole frame ran.'),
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
        ('N2874', OWNER, 'source_json_io_apply_state', JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed JsonIO.apply(Json) state from JsonIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed JsonIO.apply(Json) state from JsonIO.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2874', {})
    source_symbols.upsert_source_slice(GODOT, 'N2874', dict(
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

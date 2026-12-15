"""StatusEffect.applied(Unit, float, boolean) (N2782, bundled).

StatusEffect.applied(Unit, float, boolean) is one of the five Weather/StatusEffect
methods of N2782 (research C8-38 SLOT-B5, Tier B,
MIRROR -- the bundle java_source contains /type/).

Frame: entity-frame confirmed by the main thread at numbering 2026-12-15 (research C8-38 SLOT-B5, precedent Weather entity N2760 / C8-37 SLOT-B3): WeatherState/entity descriptors, intensity/opacity/life arithmetic computed in GD, delegate ops as descriptors, packer ops as descriptors; TransitionHandler trans/affinity/opposite are NOT slotted (frame undecided).

GD home: stem convention -- weather_*/status_effect_* in SourceContentRegistryRuntimeState.gd (the existing Weather/StatusEffect home); functions inserted in Java order around existing siblings. MIRROR: the bundle java_source contains /type/ (Weather/StatusEffect), so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD cf570163 (2026-12-15) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms checked; the createIcons shorthand hit is
Block.createIcons N1782, another class and body),
the decl+body pair 0-hit in every slice's
exact_exprs, the registry has 0
`source_status_effect_applied_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
StatusEffect.applied(Unit, float, boolean). The other four methods of the bundle have
their own register scripts and merge into the SAME
N2782 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2701 precedent); the merge is idempotent
and order preserving, so the scripts run in bundle
order and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/StatusEffect.java'
JAVA_CLASS = 'mindustry.type.StatusEffect'
PROOF = '/root/C08StatusEffectAppliedProof'
OWNER = 'SourceContentRegistryRuntimeState.source_status_effect_applied_state'
PREFIX = 'source_status_effect_applied_state'
TESTS = ['test_c08_status_effect_applied_registration', 'test_all_c08_status_effect_applied_input_evidence_is_exact', 'test_status_effect_applied_state', 'test_reference_graph_and_actual_c08_status_effect_applied']
SLICE_SOURCES = ['core/src/mindustry/type/StatusEffect.java']
EXACT_EXPRS = ['    public void applied(Unit unit, float time, boolean extend){', '        if(!extend || applyExtend) applyEffect.at(unit.x, unit.y, 0, applyColor, parentizeApplyEffect ? unit : null);', '    }']
JAVA_METHOD = 'StatusEffect.applied(Unit, float, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['StatusEffect.applied(Unit, float, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2782 proof runs headless on Linux here and waits for a Windows Godot run.', 'StatusEffect.applied(Unit, float, boolean) is CLEAN, verified FREE-check 6 steps at HEAD cf570163 (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms checked; createIcons shorthand is Block.createIcons N1782, another class/body), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_status_effect_applied_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-38 SLOT-B5): entity-frame confirmed by the main thread at numbering 2026-12-15 (research C8-38 SLOT-B5, precedent Weather entity N2760 / C8-37 SLOT-B3): WeatherState/entity descriptors, intensity/opacity/life arithmetic computed in GD, delegate ops as descriptors, packer ops as descriptors; TransitionHandler trans/affinity/opposite are NOT slotted (frame undecided).', "Bundled-slice note: this script registers ONLY StatusEffect.applied(Unit, float, boolean). The five methods of the N2782 bundle (Weather.updateEffect(WeatherState); Weather.WeatherStateComp.init(Weather); Weather.WeatherStateComp.update(); StatusEffect.applied(Unit, float, boolean); StatusEffect.createIcons(MultiPacker)) have their own register scripts and merge into the SAME N2782 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2701 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", "GD home: stem convention -- weather_*/status_effect_* in SourceContentRegistryRuntimeState.gd (the existing Weather/StatusEffect home); functions inserted in Java order around existing siblings. MIRROR: the bundle java_source contains /type/ (Weather/StatusEffect), so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.", 'StatusEffect.applied(Unit, float, boolean) live side effects are descriptor ops only; no live Weather/StatusEffect/unit/atlas object is ported.']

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
        'effect': a('Dictionary', '    public void applied(Unit unit, float time, boolean extend){', 'StatusEffect descriptor {apply_effect, apply_color, apply_extend, parentize_apply_effect}.'),
        'unit': a('Dictionary', '        if(!extend || applyExtend) applyEffect.at(unit.x, unit.y, 0, applyColor, parentizeApplyEffect ? unit : null);', 'Unit descriptor {x, y}; parent target when parentize_apply_effect.'),
        'time': a('float', '    public void applied(Unit unit, float time, boolean extend){', 'Duration argument; the Java body never reads it.'),
        'extend': a('bool', '        if(!extend || applyExtend) applyEffect.at(unit.x, unit.y, 0, applyColor, parentizeApplyEffect ? unit : null);', 'Extend flag; effect fires when not extend or apply_extend.'),
    }
    method_outputs = {
        'ops': a('Array', '        if(!extend || applyExtend) applyEffect.at(unit.x, unit.y, 0, applyColor, parentizeApplyEffect ? unit : null);', 'Single apply-effect-at op (rotation 0) or empty.'),
        'applied': a('bool', '        if(!extend || applyExtend) applyEffect.at(unit.x, unit.y, 0, applyColor, parentizeApplyEffect ? unit : null);', 'True when the effect op fired.'),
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
        ('N2782', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2782', {})
    source_symbols.upsert_source_slice(GODOT, 'N2782', dict(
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

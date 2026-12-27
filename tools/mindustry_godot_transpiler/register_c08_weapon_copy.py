"""Weapon.copy() register (N2917, C8-50 SLOT-B1, MIRROR bundle). Descriptor frame: clone is a shallow-copy callee-result sharing the bullet, shoot and parts references. Only CloneNotSupportedException is wrapped in a RuntimeException keeping its cause; any other throw propagates verbatim and a null clone returns null. FREE-check at HEAD b3629b5a: java_method exact/prefix/bare 0-hit for all five B1 methods (prefix anchored at entry start), characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2917 free in ledger/GOAL/registry, ledger 2380 / registry 24507 before slice. MIRROR bundle: bundle java_source contains /type/, so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weapon.java'
PROOF = '/root/C08WeaponCopyProof'
OWNER = 'SourceWeaponsCoreState.source_weapon_copy_state'
PREFIX = 'source_weapon_copy_state'
TESTS = ['test_c08_weapon_copy_registration', 'test_all_c08_weapon_copy_input_evidence_is_exact', 'test_weapon_copy_state', 'test_reference_graph_and_actual_c08_weapon_copy']
SLICE_SOURCES = ['core/src/mindustry/type/Weapon.java']
EXACT_EXPRS = ['    public Weapon copy(){', '        try{', '            return (Weapon)clone();', '        }catch(CloneNotSupportedException suck){', '            throw new RuntimeException("very good language design", suck);']
JAVA_METHOD = 'Weapon.copy()'
JAVA_CLASS = 'mindustry.type.Weapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weapon.copy() Windows Godot proof -- debt in GOAL.md section 5: the N2917 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): clone shallow-copy callee-result; owned generic lines not re-claimed: closing brace lines.', 'Semantics: shallow clone shares bullet, shoot and parts; CloneNotSupportedException wraps with cause kept; other throws propagate verbatim; null clone returns null.', 'Bundled-slice note: the five N2917 methods (Weapon.addStats(UnitType,Table); Weapon.flip(); Weapon.copy(); Weapon.load(); Weapon.toString()) have their own register scripts merging into the SAME N2917 ledger entry; merge idempotent and order preserving, registered in bundle order.', "MIRROR bundle: bundle java_source contains /type/, so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD b3629b5a: java_method exact/prefix/bare 0-hit for all five B1 methods (prefix anchored at entry start), characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2917 free in ledger/GOAL/registry, ledger 2380 / registry 24507 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'weapon': a('Variant', '    public Weapon copy(){', 'The weapon token being cloned.'),
        'clone_result': a('Variant', '            return (Weapon)clone();', 'clone callee result returned verbatim, null included.'),
        'clone_throws_clone_not_supported': a('bool', '        }catch(CloneNotSupportedException suck){', 'True when clone throws CloneNotSupportedException, the only wrapped leg.'),
        'clone_throws_other': a('Variant', '            return (Weapon)clone();', 'Another clone throw name, propagated verbatim, or null.'),
    }
    method_outputs = {
        'result': a('Variant', '            return (Weapon)clone();', 'The clone result verbatim, null on any throw.'),
        'shallow_shared_fields': a('Array', '            return (Weapon)clone();', 'Object fields shared with the original by the shallow clone.'),
        'thrown_error': a('Variant', '            throw new RuntimeException("very good language design", suck);', 'RuntimeException on the wrap, the other throw verbatim, else null.'),
        'thrown_message': a('Variant', '            throw new RuntimeException("very good language design", suck);', 'The wrap message, else null.'),
        'thrown_cause': a('Variant', '            throw new RuntimeException("very good language design", suck);', 'CloneNotSupportedException kept as cause on the wrap, else null.'),
        'thrown_stage': a('Variant', '    public Weapon copy(){', 'clone on any throw, else null.'),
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
        ('N2917', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2917', {})
    source_symbols.upsert_source_slice(GODOT, 'N2917', dict(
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

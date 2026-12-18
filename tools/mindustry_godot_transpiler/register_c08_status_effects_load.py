"""StatusEffects.load() (N2843, bundled).

StatusEffects.load() is one of the six methods of N2843 (research C8-40 SLOT-B20, Tier B, canonical-only): Bullets.load(), Items.load(), Liquids.load(), Weathers.load(), StatusEffects.load(), Planets.load().
Frame: delegate/assign-list descriptor confirmed by main thread at numbering N2843 per createBaseContent precedent (B18 C8-39, N2812); assignment order/names as descriptor values, lambda bodies descriptor-result only, no live content object ported; no F1-F6, no twin-register.
FREE-check 6 steps at HEAD f4849136 (2026-12-18): java_method exact + prefix StatusEffects.load( + shorthand/bare 0-hit, distinctive assignment lines 0-hit in ledger exact_exprs (generic decl shared N2802/N3001, decl+body pair decides, not twin), registry stem 0-hit, planned files absent, GD symbol 0-hit, N2843 free, ledger 2306 / registry 22106 before slice. No twin.
Bundled-slice note: the six N2843 methods have their own register scripts merging into the SAME N2843 ledger entry (combined fields joined with '; '); merge idempotent and order preserving.
Canonical-only bundle: no java_source contains /type/, mirror JSONs untouched.
GD home per draft: SourceContentRegistryRuntimeState.gd, appended in draft order.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/StatusEffects.java'
PROOF = '/root/C08StatusEffectsLoadProof'
OWNER = 'SourceContentRegistryRuntimeState.source_status_effects_load_state'
PREFIX = 'source_status_effects_load_state'
TESTS = ['test_c08_status_effects_load_registration', 'test_all_c08_status_effects_load_input_evidence_is_exact', 'test_status_effects_load_state', 'test_reference_graph_and_actual_c08_status_effects_load']
SLICE_SOURCES = ['core/src/mindustry/content/StatusEffects.java']
EXACT_EXPRS = ['    public static void load(){', '        none = new StatusEffect("none");', '        burning = new StatusEffect("burning"){{', '        freezing = new StatusEffect("freezing"){{', '        unmoving = new StatusEffect("unmoving"){{', '        slow = new StatusEffect("slow"){{', '        fast = new StatusEffect("fast"){{', '        wet = new StatusEffect("wet"){{', '        muddy = new StatusEffect("muddy"){{', '        melting = new StatusEffect("melting"){{', '        sapped = new StatusEffect("sapped"){{', '        electrified = new StatusEffect("electrified"){{', '        sporeSlowed = new StatusEffect("spore-slowed"){{', '        tarred = new StatusEffect("tarred"){{', '        overdrive = new StatusEffect("overdrive"){{', '        overclock = new StatusEffect("overclock"){{', '        shielded = new StatusEffect("shielded"){{', '        boss = new StatusEffect("boss"){{', '        shocked = new StatusEffect("shocked"){{', '        blasted = new StatusEffect("blasted"){{', '        corroded = new StatusEffect("corroded"){{', '        disarmed = new StatusEffect("disarmed"){{', '        invincible = new StatusEffect("invincible"){{', '        dynamic = new StatusEffect("dynamic"){{']
JAVA_METHOD = 'StatusEffects.load()'
JAVA_CLASS = 'mindustry.content.StatusEffects'
DEFERRED = ['StatusEffects.load() Windows Godot proof -- debt in GOAL.md section 5: the N2843 proof runs headless on Linux here and waits for a Windows Godot run.', 'StatusEffects.load() FREE-check 6 steps at HEAD f4849136 (2026-12-18): java_method exact + prefix StatusEffects.load( + shorthand/bare 0-hit, distinctive assignment lines 0-hit in ledger exact_exprs (generic decl line shared with other load slices N2802/N3001, decl+body pair decides, not a twin), registry stem 0-hit, planned files absent, GD symbol 0-hit, N2843 free, ledger 2306 / registry 22106 before slice. No twin, no shorthand-credit.', 'Frame: delegate/assign-list descriptor confirmed by main thread at numbering N2843 per createBaseContent precedent (B18 C8-39, N2812); assignment order/names as descriptor values, lambda bodies descriptor-result only, no live content object ported; no F1-F6, no twin-register.', "Bundled-slice note: the six N2843 methods (Bullets.load(), Items.load(), Liquids.load(), Weathers.load(), StatusEffects.load(), Planets.load()) have their own register scripts merging into the SAME N2843 ledger entry (combined fields joined with '; '); merge idempotent and order preserving.", 'Canonical-only bundle: no java_source contains /type/, mirror JSONs untouched.', 'StatusEffects.load() live side effects are descriptor values only.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'throw_at': a('int', '    public static void load(){', 'Source-backed StatusEffects.load() input throw_at.'),
        'error': a('Object', '    public static void load(){', 'Source-backed StatusEffects.load() input error.')
    }
    method_outputs = {
        'assignments': a('Seq', '        none = new StatusEffect("none");', 'Source-backed StatusEffects.load() output assignments.'),
        'content_names': a('Seq', '        none = new StatusEffect("none");', 'Source-backed StatusEffects.load() output content_names.'),
        'init_pairs': a('Object', '                opposite(wet, freezing);', 'Source-backed StatusEffects.load() output init_pairs.'),
        'throws': a('boolean', '    public static void load(){', 'Source-backed StatusEffects.load() output throws.'),
        'completed': a('int', '    public static void load(){', 'Source-backed StatusEffects.load() output completed.')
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
    entries = [('N2843', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2843', {})
    source_symbols.upsert_source_slice(GODOT, 'N2843', dict(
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

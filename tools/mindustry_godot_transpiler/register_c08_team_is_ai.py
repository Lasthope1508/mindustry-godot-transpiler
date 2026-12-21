"""Team.isAI() register (N2865, bundled).

Team.isAI() is one of the ten methods of N2865 (research C8-42 SLOT-A5, Tier A, canonical-only): Schematic.powerProduction(); Schematic.getSteamID(); Schematic.addSteamID(String); Schematic.removeSteamID(); Schematic.steamTitle(); Schematic.steamDescription(); Team.toString(); Team.isAI(); Team.sense(LAccess); Team.senseObject(LAccess).
Twin-register approved by Lasthope 2026-12-21: EXACT_EXPRS claims only the distinctive lines not already owned; twin-owned decl/body lines of original owner N2124 are NOT re-claimed.
FREE-check at HEAD c2cb231f: java_method exact/prefix/shorthand/bare 0-hit for all ten A5 methods, body literals twin-owned as noted, registry stems and GD symbols 0-hit, planned files absent, N2865 free, ledger 2328 / registry 22804 before slice.
Bundled-slice note: ten register scripts merge into the SAME N2865 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. Canonical-only bundle (no /type/ java_source), no mirror contract.
GD home SourceTeamsRuntimeState, Java order within the home file.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Team.java'
PROOF = '/root/C08TeamIsAiProof'
OWNER = 'SourceTeamsRuntimeState.source_team_is_ai_state'
PREFIX = 'source_team_is_ai_state'
TESTS = ['test_c08_team_is_ai_registration', 'test_all_c08_team_is_ai_input_evidence_is_exact', 'test_team_is_ai_state', 'test_reference_graph_and_actual_c08_team_is_ai']
SLICE_SOURCES = ['core/src/mindustry/game/Team.java']
EXACT_EXPRS = ['        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;']
JAVA_METHOD = 'Team.isAI()'
JAVA_CLASS = 'mindustry.game.Team'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Team.isAI() Windows Godot proof -- debt in GOAL.md section 5: the N2865 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21: EXACT_EXPRS claims only the distinctive lines not already owned; twin-owned decl/body lines of original owner N2124 are NOT re-claimed.', 'Twin-register approved by Lasthope 2026-12-21 (research C8-42 SLOT-A5, Tier A, canonical-only bundle).', 'Bundled-slice note: the ten N2865 methods (Schematic.powerProduction(); Schematic.getSteamID(); Schematic.addSteamID(String); Schematic.removeSteamID(); Schematic.steamTitle(); Schematic.steamDescription(); Team.toString(); Team.isAI(); Team.sense(LAccess); Team.senseObject(LAccess)) have their own register scripts merging into the SAME N2865 ledger entry; merge idempotent and order preserving.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'waves': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'state.rules.waves.'),
        'attack_mode': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'state.rules.attackMode.'),
        'is_campaign': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'state.isCampaign() callee result.'),
        'is_default_team': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'Whether this is state.rules.defaultTeam.'),
        'pvp': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'state.rules.pvp.')
    }
    method_outputs = {
        'is_ai': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'The full Java predicate.'),
        'attack_mode_evaluated': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'Short-circuit: attackMode read only when waves is false.'),
        'is_campaign_evaluated': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'Short-circuit: isCampaign read only when waves and attackMode are false.'),
        'default_team_checked': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'Default-team leg reached only when a mode leg is true.'),
        'pvp_checked': a('bool', '        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;', 'PvP leg reached only for a non-default team in a mode.')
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
        ('N2865', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2865', {})
    source_symbols.upsert_source_slice(GODOT, 'N2865', dict(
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

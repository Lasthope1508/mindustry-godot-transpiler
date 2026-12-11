"""PlanetGenerator.findLaunchCandidate(Sector, Sector) register (N2710, bundled).

PlanetGenerator.findLaunchCandidate(Sector, Sector) is one of the two bundled findLaunchCandidate methods of N2710 (batch C8-46, C8-34 SLOT-C2, Tier C, canonical-only).
Frame (draft C8-34 SLOT-C2): destination descriptor {id, planet, preset_present, require_unlock, allow_launch_loadout, near_ids} with allowLaunchLoadout() precomputed; selected descriptor with present=false for the null Sector; sectors is destination.planet.sectors in Java order {id, has_base, is_attacked, items, dst, dst2, best_core_type_size, is_being_played, any_default_team_core_size_ge_4}; loadout is the precomputed rules.loadout stack list {item, amount, on_planet} (JsonIO rules() callee result, F2-adjacent, never ported). tmpItems rebuilt per call, off-planet stacks dropped, duplicates accumulate; Seq.min val <= min so the last sector wins ties, dst in the loadout branch and dst2 in the preset fallback; near().contains(null) is always false. Nullable result as has_launch_sector + launch_sector_id envelope.

NOT a twin-register: java_method `PlanetGenerator.findLaunchCandidate(Sector, Sector)` is 0-hit in the ledger and the distinctive body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD 7629c8d8). One slice source for the method itself: core/src/mindustry/maps/generators/PlanetGenerator.java.

Bundled-slice note: this script registers ONLY PlanetGenerator.findLaunchCandidate(Sector, Sector). The other method of N2710 (SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector)) has its own register script and merges into the SAME N2710 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source has no /type/, so no type mirror contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/PlanetGenerator.java'
JAVA_CLASS = 'mindustry.maps.generators.PlanetGenerator'
PROOF = '/root/C08PlanetGeneratorFindLaunchCandidateProof'
OWNER = 'SourcePlanetGeneratorState.source_planet_generator_find_launch_candidate_state'
PREFIX = 'source_planet_generator_find_launch_candidate'
TESTS = ['test_c08_planet_generator_find_launch_candidate_registration', 'test_all_c08_planet_generator_find_launch_candidate_input_evidence_is_exact', 'test_planet_generator_find_launch_candidate_state', 'test_reference_graph_and_actual_c08_planet_generator_find_launch_candidate']
SLICE_SOURCES = ['core/src/mindustry/maps/generators/PlanetGenerator.java']
EXACT_EXPRS = ['    public @Nullable Sector findLaunchCandidate(Sector destination, @Nullable Sector selected){', '        if(!destination.allowLaunchLoadout() && destination.preset != null){', '            for(var stack : rules.loadout){', '                if(stack.item.isOnPlanet(destination.planet)){', '            if(selected != null && selected.planet == destination.planet && selected.hasBase() && selected.items().has(tmpItems) && !selected.isAttacked()){', '                return destination.planet.sectors.min(s -> s.hasBase() && !s.isAttacked() && s.items().has(tmpItems), s -> s.tile.v.dst(destination.tile.v));', '            Sector launchSector = selected != null && selected.planet == destination.planet && selected.hasBase() && !selected.isAttacked() ? selected : null;', '            if(destination.near().contains(launchSector)) return launchSector;', '                launchFrom = destination.near().find(s -> s.hasBase() && !s.isAttacked());', '                    launchFrom = destination.planet.sectors.min(s -> s.hasBase() && !s.isAttacked(), s -> s.tile.v.dst2(destination.tile.v));']
JAVA_METHOD = 'PlanetGenerator.findLaunchCandidate(Sector, Sector)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['PlanetGenerator.findLaunchCandidate(Sector, Sector) Windows Godot proof -- debt in GOAL.md section 5: the N2710 proof runs headless on Linux here and waits for a Windows Godot run.', 'PlanetGenerator.findLaunchCandidate(Sector, Sector) is CLEAN, verified at HEAD 7629c8d8: java_method is 0-hit in the ledger (whitespace-normalized), the distinctive body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_planet_generator_find_launch_candidate` symbols before this slice. No twin-register needed.', 'Frame (C8-34 SLOT-C2): descriptor sectors/loadout as documented; Seq.min last-wins ties (val <= min), dst vs dst2 branches, near().contains(null) always false; GD returns the nullable result in the Dictionary envelope and never mutates frame inputs; rules()/JsonIO callee is a precomputed frame value, never invoked.', 'The other method of the N2710 bundle (SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector)) is a separate GD function in the same slice with its own register script -- this script ports ONLY PlanetGenerator.findLaunchCandidate(Sector, Sector).', 'Canonical-only bundle: java_source maps/generators + maps/planet (no /type/), so no type mirror contract is created for N2710.']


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
        'destination': a('Dictionary', '    public @Nullable Sector findLaunchCandidate(Sector destination, @Nullable Sector selected){', 'Destination descriptor {id, planet, preset_present, require_unlock, allow_launch_loadout, near_ids}; allowLaunchLoadout() precomputed frame-side.'),
        'selected': a('Dictionary', '            Sector launchSector = selected != null && selected.planet == destination.planet && selected.hasBase() && !selected.isAttacked() ? selected : null;', 'Selected sector descriptor {present, id, planet, has_base, is_attacked, items, best_core_type_size, is_being_played, any_default_team_core_size_ge_4}; present=false models null.'),
        'sectors': a('Array', '                return destination.planet.sectors.min(s -> s.hasBase() && !s.isAttacked() && s.items().has(tmpItems), s -> s.tile.v.dst(destination.tile.v));', 'destination.planet.sectors descriptors in Java order with precomputed dst/dst2 to the destination tile.'),
        'loadout': a('Array', '            for(var stack : rules.loadout){', 'Precomputed rules.loadout stacks {item, amount, on_planet}; JsonIO rules() callee result, never ported.'),
    }
    method_outputs = {
        'has_launch_sector': a('bool', '            if(destination.near().contains(launchSector)) return launchSector;', 'True when a launch sector was found; false models the Java null return.'),
        'launch_sector_id': a('int', '                launchFrom = destination.near().find(s -> s.hasBase() && !s.isAttacked());', 'Id of the chosen launch sector, -1 when null.'),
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
        ('N2710', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2710', {})
    source_symbols.upsert_source_slice(GODOT, 'N2710', dict(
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

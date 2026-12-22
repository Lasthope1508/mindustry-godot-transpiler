"""UnitType.init() register (N2881, C8-42 SLOT-C6, MIRROR).

twin-register approved by Lasthope 2026-12-21 (draft C8-42 SLOT-C6): decl + for(Weapon weapon : weapons) loops + sample = constructor.get() lines are exact_exprs of original owner N2800 (evidence quotation for spawn/createIcons), envEnabled |= Env.space of N2185, initPathType(); call of N2687, if(!flying){ of N2848; none are re-claimed in N2881, only unowned distinctive body lines are claimed.
FREE-check at HEAD 1b4e861a: java_method UnitType.init( 0-hit, registry stem source_unit_type_init_state and GD symbol 0-hit (init_path_type sibling only), planned files absent, N2881 free, no shorthand-ported GD function, ledger 2344 / registry 23279 / contracts 3855 / schema 7257 / mirror contracts 125 before slice.
MIRROR bundle: java_source contains /type/; single-owner bundle, so the merged contract keyed by the godot_owner (N2701 rule) is the canonical contract itself with canonical_contract='source_api_contracts.<owner>' in the type_api_contracts shard; type_slices shard rebuilt before type_api_contracts and verified at JSON level (mirror contracts 125 -> 126).
Frame: descriptor/state frame (precedent N2800/N2871): type_desc carries field values plus example instanceof flags, weapons carry precomputed range() and bullet flags; ops in Java order, water preset before initPathType, defaults only fill unset fields, singleTarget uses pre-mirror count, mirror copies double reload/recoilTime after the recoil default, boost+flying command legs can duplicate, estimateDps and sample constructor last. GD home SourceUnitTypeState, Java order (after initPathType 889, before researchRequirements 1408).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
PROOF = '/root/C08UnitTypeInitProof'
OWNER = 'SourceUnitTypeState.source_unit_type_init_state'
PREFIX = 'source_unit_type_init_state'
TESTS = ['test_c08_unit_type_init_registration', 'test_all_c08_unit_type_init_input_evidence_is_exact', 'test_unit_type_init_state', 'test_reference_graph_and_actual_c08_unit_type_init']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['        Unit example = constructor.get();', '        allowLegStep = example instanceof Legsc || example instanceof Crawlc;', '            naval = true;', '            immunities.add(StatusEffects.wet);', '                shadowElevation = 0.11f;', '        if(deathSound == Sounds.unset){', '            wreckSound = hitSize >= 22f ? Sounds.wreckFallBig : Sounds.wreckFall;', '            lightRadius = Math.max(60f, hitSize * 2.3f);', '            autoFindTarget = !weapons.contains(w -> w.shootStatus.speedMultiplier < 0.99f) || alwaysShootWhenMoving;', '        if(flyingLayer < 0) flyingLayer = lowAltitude ? Layer.flyingUnitLow : Layer.flyingUnit;', '        clipSize = Math.max(clipSize, lightRadius * 1.1f);', '        singleTarget |= weapons.size <= 1 && !forceMultiTarget;', '            itemCapacity = Math.max(Mathf.round((int)(hitSize * 4f), 10), 10);', '            range = Float.MAX_VALUE;', '                range = Math.min(range, weapon.range() - margin);', '            fogRadius = Math.max(58f * 3f, hitSize * 2f) / 8f;', '            mechStride = 4f + (hitSize -8f)/2.1f;', '            aimDst = weapons.contains(w -> !w.rotate) ? hitSize * 2f : hitSize / 2f;', '            stepShake = Mathf.round((hitSize - 11f) / 9f);', '            engines.add(new UnitEngine(0f, -engineOffset, engineSize, -90f));', '        if(mineBeamOffset == Float.NEGATIVE_INFINITY) mineBeamOffset = hitSize / 2;', '            ab.init(this);', '                w.otherSide = mapped.size - 1;', '        weapons.each(Weapon::init);', '        canHeal = weapons.contains(w -> w.bullet.heals());', '            commands.add(UnitCommand.moveCommand);', '            defaultCommand = commands.first();', '                stances.addAll(UnitStance.stop, UnitStance.holdFire, UnitStance.pursueTarget, UnitStance.patrol);', '        estimateDps();']
JAVA_METHOD = 'UnitType.init()'
JAVA_CLASS = 'mindustry.type.UnitType'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UnitType.init() Windows Godot proof -- debt in GOAL.md section 5: the N2881 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21 (draft C8-42 SLOT-C6): decl + for(Weapon weapon : weapons) loops + sample = constructor.get() lines are exact_exprs of original owner N2800, envEnabled |= Env.space of N2185, initPathType(); call of N2687, if(!flying){ of N2848; none are re-claimed in N2881, only unowned distinctive body lines are claimed. FREE-check at HEAD 1b4e861a: java_method UnitType.init( 0-hit, registry stem and GD symbol 0-hit, planned files absent, N2881 free, no shorthand-ported GD function.', 'Frame: descriptor/state frame (precedent N2800/N2871): type_desc field values plus example instanceof flags, weapons with precomputed range() and bullet flags; ops in Java order, water preset before initPathType, defaults only fill unset (-1/unset/null) fields, singleTarget uses pre-mirror weapon count, mirror copies flip and double reload/recoilTime after the recoil default with otherSide cross-links, default commands can duplicate rebuild/assist/mine when canBoost and flying both hold, default stances by canAttack/flying/canBoost, estimateDps and sample constructor last.', "MIRROR bundle: java_source contains /type/; single-owner bundle, merged contract keyed by the godot_owner (N2701 rule) with canonical_contract='source_api_contracts.<owner>' in the type_api_contracts shard; type_slices rebuilt before type_api_contracts, verified at JSON level."]


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'type_desc': a('Dictionary', '        Unit example = constructor.get();', 'Field values plus example instanceof flags.'),
        'weapons': a('Array', '        for(Weapon w : weapons){', 'Weapons with precomputed range() and bullet flags.'),
        'abilities': a('Array', '        for(Ability ab : abilities){', 'Ability names, init in order.'),
        'commands': a('Array', '        if(commands.size == 0){', 'Preset commands; defaults only when empty.'),
        'stances': a('Array', '        if(stances.size == 0){', 'Preset stances; defaults only when empty.'),
        'engines': a('Array', '            engines.add(new UnitEngine(0f, -engineOffset, engineSize, -90f));', 'Preset engines; default engine appended when engineSize > 0.'),
    }
    method_outputs = {
        'ops': a('Array', '        super.init();', 'Ops in Java order, estimateDps and sample last.'),
        'allow_leg_step': a('bool', '        allowLegStep = example instanceof Legsc || example instanceof Crawlc;', 'Leg or crawl example.'),
        'naval': a('bool', '            naval = true;', 'Water preset forces naval.'),
        'can_drown': a('bool', '            canDrown = false;', 'Water preset clears canDrown.'),
        'emit_walk_sound': a('bool', '            emitWalkSound = false;', 'Water preset clears emitWalkSound.'),
        'omni_movement': a('bool', '            omniMovement = false;', 'Water preset clears omniMovement.'),
        'immunities_added': a('Array', '            immunities.add(StatusEffects.wet);', 'Wet immunity added by water preset.'),
        'shadow_elevation': a('float', '                shadowElevation = 0.11f;', 'Negative shadow elevation defaults to 0.11 in water preset.'),
        'env_enabled': a('int', '            envEnabled |= Env.space;', 'Flying adds Env.space (2).'),
        'death_sound': a('Variant', '        if(deathSound == Sounds.unset){', 'Unset death sound by hitSize tiers 12/22.'),
        'wreck_sound': a('Variant', '            wreckSound = hitSize >= 22f ? Sounds.wreckFallBig : Sounds.wreckFall;', 'Unset wreck sound by hitSize 22.'),
        'light_radius': a('float', '            lightRadius = Math.max(60f, hitSize * 2.3f);', '-1 light radius defaults.'),
        'auto_find_target': a('bool', '            autoFindTarget = !weapons.contains(w -> w.shootStatus.speedMultiplier < 0.99f) || alwaysShootWhenMoving;', 'Slowing shoot status disables auto-find unless alwaysShootWhenMoving.'),
        'flying_layer': a('float', '        if(flyingLayer < 0) flyingLayer = lowAltitude ? Layer.flyingUnitLow : Layer.flyingUnit;', 'Negative flying layer defaults 90 low / 115.'),
        'clip_size': a('float', '        clipSize = Math.max(clipSize, lightRadius * 1.1f);', 'Clip size at least lightRadius * 1.1.'),
        'single_target': a('bool', '        singleTarget |= weapons.size <= 1 && !forceMultiTarget;', 'Pre-mirror weapon count decides.'),
        'item_capacity': a('int', '            itemCapacity = Math.max(Mathf.round((int)(hitSize * 4f), 10), 10);', 'Negative capacity defaults, round truncates to step 10.'),
        'range': a('float', '            range = Float.MAX_VALUE;', 'Min attack-weapon range minus margin 4, mineRange fallback.'),
        'max_range': a('float', '                maxRange = Math.max(maxRange, weapon.range() - margin);', 'Max attack-weapon range minus margin 4, mineRange fallback.'),
        'fog_radius': a('float', '            fogRadius = Math.max(58f * 3f, hitSize * 2f) / 8f;', 'Negative fog radius defaults.'),
        'mech_stride': a('float', '            mechStride = 4f + (hitSize -8f)/2.1f;', 'Negative mech stride defaults.'),
        'segment_spacing': a('float', '            segmentSpacing = hitSize;', 'Negative segment spacing defaults to hitSize.'),
        'aim_dst': a('float', '            aimDst = weapons.contains(w -> !w.rotate) ? hitSize * 2f : hitSize / 2f;', 'Fixed weapon doubles aim distance.'),
        'step_shake': a('float', '            stepShake = Mathf.round((hitSize - 11f) / 9f);', 'Negative step shake defaults via Mathf.round.'),
        'mech_step_particles': a('bool', '            mechStepParticles = hitSize > 15f;', 'Only set inside the stepShake default branch.'),
        'engines': a('Array', '            engines.add(new UnitEngine(0f, -engineOffset, engineSize, -90f));', 'Default engine descriptor appended when engineSize > 0.'),
        'tread_effect': a('Variant', '        if(treadEffect == null){', 'Null tread effect becomes lifetime 50 layer debris descriptor.'),
        'mine_beam_offset': a('float', '        if(mineBeamOffset == Float.NEGATIVE_INFINITY) mineBeamOffset = hitSize / 2;', 'Negative-infinity offset defaults to hitSize / 2.'),
        'weapons': a('Array', '                w.otherSide = mapped.size - 1;', 'Mapped weapons with mirror copies, doubled reload/recoil.'),
        'can_heal': a('bool', '        canHeal = weapons.contains(w -> w.bullet.heals());', 'Any healing bullet after mapping.'),
        'can_attack': a('bool', '        canAttack = weapons.contains(w -> !w.noAttack);', 'Any attacking weapon after mapping.'),
        'commands': a('Array', '            commands.add(UnitCommand.moveCommand);', 'Default commands; boost+flying legs can duplicate.'),
        'default_command': a('Variant', '            defaultCommand = commands.first();', 'Null default becomes first command.'),
        'stances': a('Array', '                stances.addAll(UnitStance.stop, UnitStance.holdFire, UnitStance.pursueTarget, UnitStance.patrol);', 'Default stances by canAttack/flying/canBoost.'),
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
        ('N2881', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2881', {})
    source_symbols.upsert_source_slice(GODOT, 'N2881', dict(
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

"""SaveVersion.readMeta(DataInput, WorldContext) (N2797, bundled).

SaveVersion.readMeta(DataInput, WorldContext) is one of the four methods of N2797
(research C8-39 SLOT-B3, Tier B, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN stream-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2778-N2781/N2791/N2795); readMeta JsonIO chỉ callee-result, không port thân F2 -- recorded here and in deferred.

Frame: read_string_map descriptor; wave/wavetime/tick parsed in GD (invalid/absent -> default, wavetime default = OLD rules waveSpacing); stats/rules/locales JsonIO callee results; empty spawns -> waves_get; sector assign + apply_rules; serpulo+scorching -> erekir; non-headless viewpos tryFromString parse in GD (absent/invalid -> zero), camera/player set, controlledType assign, Team.get ((byte)id)&0xff pin 258->2, player team set only !net.client && team != derelict(0), controlGroups assign only non-null + equal length; by_name lookup default triple-backslash, fallback Unknown 1x1 map.

GD home: stem convention -- all four in
SourceSaveIOState.gd in Java order (readStringMap
184/CustomChunk.read 209 after writeStringMap 176
before shouldWrite 214; readMeta 151/writeMap 199
after writeMeta 112 before writeTeamBlocks 380).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD b6b637c0 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix and
shorthand forms too), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_save_version_read_meta_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice. Owned
generic lines not re-quoted: StringMap map = readStringMap(stream); (N2771) and if(!headless){ (N2775) not re-quoted.

Bundled-slice note: this script registers ONLY
SaveVersion.readMeta(DataInput, WorldContext). The other methods of the bundle
have their own register scripts and merge into
the SAME N2797 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveVersion.java'
PROOF = '/root/C08SaveVersionReadMetaProof'
OWNER = 'SourceSaveIOState.source_save_version_read_meta_state'
TESTS = ['test_c08_save_version_read_meta_registration', 'test_all_c08_save_version_read_meta_input_evidence_is_exact', 'test_save_version_read_meta_state', 'test_reference_graph_and_actual_c08_save_version_read_meta']
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveVersion.java',
]
EXACT_EXPRS = ['    public void readMeta(DataInput stream, WorldContext context) throws IOException{', '        state.wave = map.getInt("wave");', '        state.wavetime = map.getFloat("wavetime", state.rules.waveSpacing);', '        state.tick = map.getFloat("tick");', '        state.stats = JsonIO.read(GameStats.class, map.get("stats", "{}"));', '        state.rules = JsonIO.read(Rules.class, map.get("rules", "{}"));', '        state.mapLocales = JsonIO.read(MapLocales.class, map.get("locales", "{}"));', '        if(state.rules.spawns.isEmpty()) state.rules.spawns = waves.get();', '        if(context.getSector() != null){', '            state.rules.sector = context.getSector();', '                state.rules.sector.planet.applyRules(state.rules);', '        if(state.rules.planet == Planets.serpulo && state.rules.hasEnv(Env.scorching)){', '            state.rules.planet = Planets.erekir;']
JAVA_METHOD = 'SaveVersion.readMeta(DataInput, WorldContext)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['SaveVersion.readMeta(DataInput, WorldContext) Windows Godot proof -- debt in GOAL.md section 5: the N2797 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveVersion.readMeta(DataInput, WorldContext) is CLEAN, verified FREE-check 6 steps at HEAD b6b637c0 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, prefix and shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_save_version_read_meta_state symbols, planned test/register/proof files absent, GD symbol 0-hit, N2797 free. No twin-register needed. Owned lines not re-quoted: StringMap map = readStringMap(stream); (N2771) and if(!headless){ (N2775) not re-quoted.', 'Frame: read_string_map descriptor; wave/wavetime/tick parsed in GD (invalid/absent -> default, wavetime default = OLD rules waveSpacing); stats/rules/locales JsonIO callee results; empty spawns -> waves_get; sector assign + apply_rules; serpulo+scorching -> erekir; non-headless viewpos tryFromString parse in GD (absent/invalid -> zero), camera/player set, controlledType assign, Team.get ((byte)id)&0xff pin 258->2, player team set only !net.client && team != derelict(0), controlGroups assign only non-null + equal length; by_name lookup default triple-backslash, fallback Unknown 1x1 map. MAIN THREAD XÁC NHẬN stream-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2778-N2781/N2791/N2795); readMeta JsonIO chỉ callee-result, không port thân F2. (research C8-39 SLOT-B3)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778/N2796 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2797 bundle (SaveVersion.readMeta(DataInput, WorldContext); SaveVersion.writeMap(DataOutput); SaveFileReader.readStringMap(DataInput); SaveFileReader.CustomChunk.read(DataInput, int)) have their own register scripts and merge into the SAME N2797 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- all four in SourceSaveIOState.gd in Java order readStringMap 184/CustomChunk.read 209 (after writeStringMap 176, before shouldWrite 214) and readMeta 151/writeMap 199 (after writeMeta 112, before writeTeamBlocks 380). Canonical-only: io/ has no /type/, no mirror.']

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
        'map': a('Dictionary', '        state.wave = map.getInt("wave");', 'readStringMap descriptor result tags.'),
        'wave_spacing': a('float', '        state.wavetime = map.getFloat("wavetime", state.rules.waveSpacing);', 'OLD rules waveSpacing default.'),
        'stats': a('Variant', '        state.stats = JsonIO.read(GameStats.class, map.get("stats", "{}"));', 'JsonIO callee result.'),
        'rules': a('Variant', '        state.rules = JsonIO.read(Rules.class, map.get("rules", "{}"));', 'JsonIO callee result descriptor.'),
        'locales': a('Variant', '        state.mapLocales = JsonIO.read(MapLocales.class, map.get("locales", "{}"));', 'JsonIO callee result.'),
        'rules_spawns_empty': a('bool', '        if(state.rules.spawns.isEmpty()) state.rules.spawns = waves.get();', 'Parsed rules spawns emptiness.'),
        'waves_spawns': a('Variant', '        if(state.rules.spawns.isEmpty()) state.rules.spawns = waves.get();', 'waves.get() callee result.'),
        'sector': a('Variant', '        if(context.getSector() != null){', 'context.getSector() result or null.'),
        'rules_planet': a('String', '        if(state.rules.planet == Planets.serpulo && state.rules.hasEnv(Env.scorching)){', 'Rules planet name at the check.'),
        'rules_has_scorching': a('bool', '        if(state.rules.planet == Planets.serpulo && state.rules.hasEnv(Env.scorching)){', 'rules.hasEnv(Env.scorching) result.'),
        'headless': a('bool', '            Tmp.v1.tryFromString(map.get("viewpos"));', 'Vars.headless flag.'),
        'controlled_type': a('Variant', '            control.input.controlledType = content.getByName(ContentType.unit, map.get("controlledType", "<none>"));', 'content.getByName callee result.'),
        'default_team_id': a('int', '            Team team = Team.get(map.getInt("playerteam", state.rules.defaultTeam.id));', 'rules.defaultTeam.id.'),
        'net_client': a('bool', '            if(!net.client() && team != Team.derelict){', 'net.client() result.'),
        'control_groups': a('Variant', '            var groups = JsonIO.read(IntSeq[].class, map.get("controlGroups", "null"));', 'JsonIO callee result or null.'),
        'control_groups_length': a('int', '            if(groups != null && groups.length == control.input.controlGroups.length){', 'Current controlGroups length.'),
        'matched_map': a('Variant', '            "name", map.get("mapname", "Unknown"),', 'maps.byName callee result or null.'),
    }
    method_outputs = {
        'ops': a('Array', '    public void readMeta(DataInput stream, WorldContext context) throws IOException{', 'Descriptor ops in Java order.'),
        'wave': a('int', '        state.wave = map.getInt("wave");', 'Parsed wave, default 0.'),
        'wavetime': a('float', '        state.wavetime = map.getFloat("wavetime", state.rules.waveSpacing);', 'Parsed wavetime or waveSpacing.'),
        'tick': a('float', '        state.tick = map.getFloat("tick");', 'Parsed tick, default 0.'),
        'stats': a('Variant', '        state.stats = JsonIO.read(GameStats.class, map.get("stats", "{}"));', 'Assigned stats.'),
        'rules': a('Dictionary', '        state.rules = JsonIO.read(Rules.class, map.get("rules", "{}"));', 'Rules descriptor with spawns/sector/planet mutations.'),
        'locales': a('Variant', '        state.mapLocales = JsonIO.read(MapLocales.class, map.get("locales", "{}"));', 'Assigned locales.'),
        'spawns_replaced': a('bool', '        if(state.rules.spawns.isEmpty()) state.rules.spawns = waves.get();', 'Whether spawns came from waves.get().'),
        'sector': a('Variant', '            state.rules.sector = context.getSector();', 'Assigned sector or null.'),
        'planet': a('String', '            state.rules.planet = Planets.erekir;', 'Final rules planet name.'),
        'view': a('Variant', '            Core.camera.position.set(Tmp.v1);', 'Parsed viewpos or null when headless.'),
        'controlled_type': a('Variant', '            control.input.controlledType = content.getByName(ContentType.unit, map.get("controlledType", "<none>"));', 'Assigned controlled type or null when headless.'),
        'player_team_id': a('int', '                player.team(team);', 'Assigned team id or -1.'),
        'control_groups': a('Variant', '                control.input.controlGroups = groups;', 'Assigned groups or null.'),
        'map': a('Variant', '            "name", map.get("mapname", "Unknown"),', 'Matched map or Unknown 1x1 fallback.'),
        'map_name_lookup': a('String', '            "name", map.get("mapname", "Unknown"),', 'byName lookup key (triple-backslash default).'),
        'completed': a('bool', '    public void readMeta(DataInput stream, WorldContext context) throws IOException{', 'Always true in descriptor frame.'),
    }
    return method_inputs, method_outputs

def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
        ('N2797', OWNER, 'source_save_version_read_meta_state', JAVA_FILE, 'mindustry.io.SaveVersion', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveVersion.readMeta(DataInput, WorldContext) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveVersion.readMeta(DataInput, WorldContext) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2797', {})
    source_symbols.upsert_source_slice(GODOT, 'N2797', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.SaveVersion'),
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

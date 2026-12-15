"""SaveVersion.writeMeta(DataOutput, StringMap) (N2781, bundled).

SaveVersion.writeMeta(DataOutput, StringMap) is one of the four methods of N2781
(research C8-38 SLOT-B4, Tier B, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN stream-descriptor frame khi cấp số 2026-12-15 (tiền lệ B1 N2778/B2 N2779/B3 N2780 đã push) + save-event descriptor; load version/header descriptor + throw wrap nguyên văn; writeMeta tags descriptor, JsonIO là callee-result KHÔNG trích thân JsonIO (không đụng F2) -- recorded here and in deferred.

Frame: campaign prepare/save_info descriptor, node_save per tech node in order, result starts as tags copy (null tags empty) then merge defaults OVERWRITE tags (ObjectMap.merge=putAll); String.valueOf stringification in GD (float tick/wavetime Java format, bool true/false); headless/control/player/sector-preset branches computed in GD; JsonIO values are callee-result descriptors, JsonIO body not quoted (F2 untouched); write_string_map last. Non-headless with no control dereferences control.input for controlledType (NullPointerException descriptor, no write).

GD home: stem convention -- all four in
SourceSaveIOState.gd in Java order.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD b9c345d2 (2026-12-15) verified the
java_method exact 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms checked -- SaveIO.write(/load( shorthand hits
are other overloads), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_save_version_write_meta_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice. Generic
lines already owned not re-quoted.

Bundled-slice note: this script registers ONLY
SaveVersion.writeMeta(DataOutput, StringMap). The other methods of the bundle
have their own register scripts and merge into
the SAME N2781 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveVersion.java'
PROOF = '/root/C08SaveVersionWriteMetaProof'
OWNER = 'SourceSaveIOState.source_save_version_write_meta_state'
TESTS = ['test_c08_save_version_write_meta_registration', 'test_all_c08_save_version_write_meta_input_evidence_is_exact', 'test_save_version_write_meta_state', 'test_reference_graph_and_actual_c08_save_version_write_meta']
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveVersion.java',
]
EXACT_EXPRS = ['    public void writeMeta(DataOutput stream, StringMap tags) throws IOException{', '        if(state.isCampaign()){', '            state.rules.sector.info.prepare(state.rules.sector);', '            state.rules.sector.saveInfo();', '            node.save();', '        StringMap result = new StringMap();', '        if(tags != null) result.putAll(tags);', '        writeStringMap(stream, result.merge(StringMap.of(', '            "saved", Time.millis(),', '            "playtime", headless ? 0 : control.saves.getTotalPlaytime(),', '            "build", Version.build,', '            "mapname", state.map.name(),', '            "wave", state.wave,', '            "tick", state.tick,', '            "wavetime", state.wavetime,', '            "stats", JsonIO.write(state.stats),', '            "rules", JsonIO.write(state.rules),', '            "sectorPreset", state.rules.sector != null && state.rules.sector.preset != null ? state.rules.sector.preset.name : "", //empty string is a placeholder for null (null is possible but may be finicky)', '            "locales", JsonIO.write(state.mapLocales),', '            "mods", JsonIO.write(mods.getModStrings().toArray(String.class)),', '            "controlGroups", headless || control == null ? "null" : JsonIO.write(control.input.controlGroups),', '            "width", world.width(),', '            "height", world.height(),', '            "viewpos", Tmp.v1.set(player == null ? Vec2.ZERO : player).toString(),', '            "controlledType", headless || control.input.controlledType == null ? "null" : control.input.controlledType.name,', '            "nocores", state.rules.defaultTeam.cores().isEmpty(),', '            "playerteam", player == null ? state.rules.defaultTeam.id : player.team().id,', '            "hasExternalAssets", state.data.getAllExternalAssets().size > 0']
JAVA_METHOD = 'SaveVersion.writeMeta(DataOutput, StringMap)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['SaveVersion.writeMeta(DataOutput, StringMap) Windows Godot proof -- debt in GOAL.md section 5: the N2781 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveVersion.writeMeta(DataOutput, StringMap) is CLEAN, verified FREE-check 6 steps at HEAD b9c345d2 (2026-12-15): java_method exact 0-hit (whitespace-normalized, `(` terminator; shorthand SaveIO.write(/load( hits are the Fi/String overloads N2735/N2771, not this overload), decl+distinctive body pair 0-hit in ledger exact_exprs, registry 0 source_save_version_write_meta_state symbols, planned test/register/proof files absent, GD symbol 0-hit, N2781 free. No twin-register needed. Generic lines already owned not re-quoted.', 'Frame: campaign prepare/save_info descriptor, node_save per tech node in order, result starts as tags copy (null tags empty) then merge defaults OVERWRITE tags (ObjectMap.merge=putAll); String.valueOf stringification in GD (float tick/wavetime Java format, bool true/false); headless/control/player/sector-preset branches computed in GD; JsonIO values are callee-result descriptors, JsonIO body not quoted (F2 untouched); write_string_map last. Non-headless with no control dereferences control.input for controlledType (NullPointerException descriptor, no write). MAIN THREAD XÁC NHẬN stream-descriptor frame khi cấp số 2026-12-15 (tiền lệ B1 N2778/B2 N2779/B3 N2780 đã push) + save-event descriptor; load version/header descriptor + throw wrap nguyên văn; writeMeta tags descriptor, JsonIO là callee-result KHÔNG trích thân JsonIO (không đụng F2) -- recorded here and in deferred. (research C8-38 SLOT-B4)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778/N2779/N2780 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2781 bundle (SaveIO.write(OutputStream, SaveOptions); SaveIO.load(Fi, WorldContext); SaveIO.load(InputStream, WorldContext); SaveVersion.writeMeta(DataOutput, StringMap)) have their own register scripts and merge into the SAME N2781 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- all four in SourceSaveIOState.gd in Java order write(OutputStream) 126/load(Fi,Context) 147/load(InputStream,Context) 163 (between write(Fi) 122/load(Fi) 143/getVersion 182) and writeMeta 112 (between readCustomChunks 99 and writeTeamBlocks 380). Canonical-only: io/ has no /type/, no mirror.']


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
        'tags': a('Variant', '        if(tags != null) result.putAll(tags);', 'StringMap tags descriptor; null means empty result start.'),
        'is_campaign': a('bool', '        if(state.isCampaign()){', 'state.isCampaign() descriptor.'),
        'tech_nodes': a('Array', '            node.save();', 'TechTree.all node name descriptors, saved in order.'),
        'saved_millis': a('int', '            "saved", Time.millis(),', 'Time.millis() descriptor.'),
        'headless': a('bool', '            "playtime", headless ? 0 : control.saves.getTotalPlaytime(),', 'headless descriptor for playtime/controlGroups/controlledType.'),
        'total_playtime': a('int', '            "playtime", headless ? 0 : control.saves.getTotalPlaytime(),', 'control.saves.getTotalPlaytime() descriptor.'),
        'build': a('int', '            "build", Version.build,', 'Version.build descriptor.'),
        'map_name': a('String', '            "mapname", state.map.name(),', 'state.map.name() descriptor.'),
        'wave': a('int', '            "wave", state.wave,', 'state.wave descriptor.'),
        'tick': a('float', '            "tick", state.tick,', 'state.tick descriptor; Java float stringification in GD.'),
        'wavetime': a('float', '            "wavetime", state.wavetime,', 'state.wavetime descriptor; Java float stringification in GD.'),
        'stats_json': a('String', '            "stats", JsonIO.write(state.stats),', 'JsonIO.write(state.stats) callee-result descriptor.'),
        'rules_json': a('String', '            "rules", JsonIO.write(state.rules),', 'JsonIO.write(state.rules) callee-result descriptor.'),
        'sector_preset': a('Variant', '            "sectorPreset", state.rules.sector != null && state.rules.sector.preset != null ? state.rules.sector.preset.name : "", //empty string is a placeholder for null (null is possible but may be finicky)', 'Sector preset name descriptor; null becomes empty string.'),
        'locales_json': a('String', '            "locales", JsonIO.write(state.mapLocales),', 'JsonIO.write(state.mapLocales) callee-result descriptor.'),
        'mods_json': a('String', '            "mods", JsonIO.write(mods.getModStrings().toArray(String.class)),', 'JsonIO.write(mod strings) callee-result descriptor.'),
        'control_present': a('bool', '            "controlGroups", headless || control == null ? "null" : JsonIO.write(control.input.controlGroups),', 'Whether control is non-null.'),
        'control_groups_json': a('String', '            "controlGroups", headless || control == null ? "null" : JsonIO.write(control.input.controlGroups),', 'JsonIO.write(controlGroups) callee-result descriptor.'),
        'width': a('int', '            "width", world.width(),', 'world.width() descriptor.'),
        'height': a('int', '            "height", world.height(),', 'world.height() descriptor.'),
        'viewpos': a('String', '            "viewpos", Tmp.v1.set(player == null ? Vec2.ZERO : player).toString(),', 'Tmp.v1 viewpos toString callee-result descriptor.'),
        'controlled_type': a('Variant', '            "controlledType", headless || control.input.controlledType == null ? "null" : control.input.controlledType.name,', 'controlledType name descriptor; null becomes "null".'),
        'cores_empty': a('bool', '            "nocores", state.rules.defaultTeam.cores().isEmpty(),', 'defaultTeam cores isEmpty descriptor for nocores.'),
        'player_present': a('bool', '            "playerteam", player == null ? state.rules.defaultTeam.id : player.team().id,', 'Whether player is non-null.'),
        'player_team_id': a('int', '            "playerteam", player == null ? state.rules.defaultTeam.id : player.team().id,', 'player.team().id descriptor.'),
        'default_team_id': a('int', '            "playerteam", player == null ? state.rules.defaultTeam.id : player.team().id,', 'state.rules.defaultTeam.id descriptor.'),
        'external_assets_size': a('int', '            "hasExternalAssets", state.data.getAllExternalAssets().size > 0', 'getAllExternalAssets().size descriptor; hasExternalAssets is size > 0.'),
    }
    method_outputs = {
        'ops': a('Array', '        writeStringMap(stream, result.merge(StringMap.of(', 'Campaign/node_save/write_string_map descriptor ops in Java order.'),
        'result': a('Dictionary', '        StringMap result = new StringMap();', 'Merged StringMap descriptor; defaults overwrite tags.'),
        'count': a('int', '        writeStringMap(stream, result.merge(StringMap.of(', 'Merged entry count.'),
        'error': a('String', '            "controlledType", headless || control.input.controlledType == null ? "null" : control.input.controlledType.name,', 'NullPointerException descriptor on non-headless no-control; empty otherwise.'),
        'thrown': a('bool', '            "controlledType", headless || control.input.controlledType == null ? "null" : control.input.controlledType.name,', 'True on the controlledType null dereference.'),
        'completed': a('bool', '        writeStringMap(stream, result.merge(StringMap.of(', 'True when write_string_map runs.'),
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
        ('N2781', OWNER, 'source_save_version_write_meta_state', JAVA_FILE, 'mindustry.io.SaveVersion', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveVersion.writeMeta(DataOutput, StringMap) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveVersion.writeMeta(DataOutput, StringMap) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2781', {})
    source_symbols.upsert_source_slice(GODOT, 'N2781', dict(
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

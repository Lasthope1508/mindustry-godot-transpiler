"""MapObjectives.TimerObjective.text() (N2647, bundled).

MapObjectives.TimerObjective.text() (core/src/mindustry/game/MapObjectives.java) is one of the five
bundled methods of N2647 (batch C8-34,
C8-29 SLOT-B14, Tier B, the
SectorInfo + objectives x5 bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2647 ports SectorInfo.exportRates(), SectorInfo.anyExports(), SectorInfo.importStats(Planet), MapObjectives.DestroyBlocksObjective.progress(), MapObjectives.TimerObjective.text()):
        public String text(){
            if(text != null){
                int i = (int)((duration * state.rules.objectiveTimerMultiplier - countup) / 60f);
                StringBuilder timeString = new StringBuilder();
                int m = i / 60;
                int s = i % 60;
                if(m > 0){
                    timeString.append(m);
                    timeString.append(":");
                    if(s < 10){
                        timeString.append("0");
                    }
                }
                timeString.append(s);
                if(text.startsWith("@")){
                    if(state.mapLocales.containsProperty(text.substring(1))){
                        try{
                            return state.mapLocales.getFormatted(text.substring(1), timeString.toString());
                        }catch(IllegalArgumentException e){
                            text = "";
                        }
                    }
                    return Core.bundle.format(text.substring(1), timeString.toString());
                }else{
                    try{
                        return Core.bundle.formatString(text, timeString.toString());
                    }catch(IllegalArgumentException e){
                        text = "";
                    }
                }
            }
            return null;
        }

Bundled-slice note: this script registers ONLY
the MapObjectives.TimerObjective.text(). The other four methods have
their own register scripts and merge into the
SAME N2647 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
PROOF = '/root/C08TimerObjectiveTextProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_timer_objective_text_state'
TESTS = ['test_c08_timer_objective_text_registration', 'test_all_c08_timer_objective_text_input_evidence_is_exact', 'test_timer_objective_text_state', 'test_reference_graph_and_actual_c08_timer_objective_text']
# The slice sources the N2647 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/game/MapObjectives.java',
]
EXACT_EXPRS = ['        public String text(){', '                return Core.bundle.formatString(text, timeString.toString());', '    public static class TimerObjective extends MapObjective{']
JAVA_METHOD = 'MapObjectives.TimerObjective.text()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['MapObjectives.TimerObjective.text() Windows Godot proof -- debt in GOAL.md section 5: the N2647 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.TimerObjective.text() is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `MapObjectives.TimerObjective.text()` is 0-hit (whitespace-normalized), the decl+return pair (decl `public String text(){` is shared with the 12 N2638 text() methods, but the distinctive return line `return Core.bundle.formatString(text, timeString.toString());` is 0-hit in ledger exact_exprs) is 0-hit, and the registry has 0 `source_map_objectives_timer_objective_text_state` symbols before this slice. No GD function computes this yet. Anchor correction from the C8-30 draft: the C8-29 anchor rl=579 (`return null;`) is generic and substring-matches N2638 -- the distinctive return line is rl=576.', 'The other four N2647 methods (SectorInfo.exportRates(), SectorInfo.anyExports(), SectorInfo.importStats(Planet), MapObjectives.DestroyBlocksObjective.progress()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the MapObjectives.TimerObjective.text().', 'The catch-mutation `text = ""` is NOT modeled -- proof only uses valid format strings; the three formatted results arrive precomputed for the same time string and GD only picks the branch.', 'A null text returns null: GD returns null directly, never str(null) which would be "<null>" (the N2644 lesson). Java int cast truncates and Java % keeps the dividend sign -- GD int() and % behave the same.']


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
        'text': a('String', '            if(text != null){', 'The timer text, nullable (MapObjectives.java:543).'),
        'duration': a('float', '                int i = (int)((duration * state.rules.objectiveTimerMultiplier - countup) / 60f);', 'The timer duration in ticks (MapObjectives.java:544).'),
        'multiplier': a('float', '                int i = (int)((duration * state.rules.objectiveTimerMultiplier - countup) / 60f);', 'The objective timer multiplier (MapObjectives.java:544).'),
        'countup': a('float', '                int i = (int)((duration * state.rules.objectiveTimerMultiplier - countup) / 60f);', 'The elapsed countup in ticks (MapObjectives.java:544).'),
        'is_bundle_key': a('bool', '                if(text.startsWith("@")){', 'Whether the text starts with "@" (MapObjectives.java:561).'),
        'has_locale': a('bool', '                    if(state.mapLocales.containsProperty(text.substring(1))){', 'Whether mapLocales has the bundle key (MapObjectives.java:562).'),
        'locale_formatted': a('String', '                            return state.mapLocales.getFormatted(text.substring(1), timeString.toString());', 'The precomputed mapLocales.getFormatted result (MapObjectives.java:564).'),
        'bundle_formatted': a('String', '                    return Core.bundle.format(text.substring(1), timeString.toString());', 'The precomputed Core.bundle.format result (MapObjectives.java:569).'),
        'bundle_format_string': a('String', '                        return Core.bundle.formatString(text, timeString.toString());', 'The precomputed Core.bundle.formatString result (MapObjectives.java:576).'),
    }
    method_outputs = {
        'text': a('String', '                return Core.bundle.formatString(text, timeString.toString());', 'The formatted timer text, or null when the text is null (MapObjectives.java:576-580).')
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
        ('N2647', OWNER, 'source_map_objectives_timer_objective_text', JAVA_FILE, 'mindustry.game.MapObjectives.TimerObjective', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapObjectives.TimerObjective.text() state from core/src/mindustry/game/MapObjectives.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapObjectives.TimerObjective.text() state from core/src/mindustry/game/MapObjectives.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2647', {})
    source_symbols.upsert_source_slice(GODOT, 'N2647', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.MapObjectives.TimerObjective'),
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

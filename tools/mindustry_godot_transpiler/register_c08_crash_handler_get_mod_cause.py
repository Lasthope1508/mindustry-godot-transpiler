"""Register CrashHandler.getModCause(Throwable) (N2661, bundled).

CrashHandler.getModCause(Throwable) (CrashHandler.java:120-137) is the
first of the five bundled methods of N2661 (batch C8-37
SLOT-B10, Tier B: net/misc x5):
    public static @Nullable LoadedMod getModCause(Throwable e){
        if(Vars.mods == null) return null;
        try{
            for(var element : e.getStackTrace()){
                String name = element.getClassName();
                if(!name.matches("(mindustry|arc|java|javax|sun|jdk)\\..*")){
                    for(var mod : mods.list()){
                        if(mod.meta.main != null && getMatches(mod.meta.main, name) > 0){
                            return mod;
                        }else if(element.getFileName() != null && element.getFileName().endsWith(".js") && element.getFileName().startsWith(mod.name + "/")){
                            return mod;
                        }
                    }
                }
            }
        }catch(Throwable ignored){}
        return null;
    }
on `public class CrashHandler` (CrashHandler.java:20).
Frame (C8-30 SLOT-B10): the frame supplies Vars.mods presence plus the
precomputed stack-trace entries (class name + file name) and the mod
list (name + meta.main) in mods.list() order. GD returns the matching
mod NAME (String) or null in the envelope -- a LoadedMod object is
never modeled in GD. GD calls the new
source_crash_handler_get_matches_state for the match test (same
slice, same file). The system-class regex
`(mindustry|arc|java|javax|sun|jdk)\\..*` is a full match, so GD
checks begins_with on each prefix with its trailing dot.
GD home: SourceNetState.gd (mirror -- the bundle's
java_source contains "/type/" via UnitType, so the
merged contract mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 46d47f99 (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, "(" terminator), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
CrashHandler.getModCause(Throwable). The other four methods of
the bundle have their own register scripts and
merge into the SAME N2661 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/CrashHandler.java'
PROOF = '/root/C08CrashHandlerGetModCauseProof'
OWNER = 'SourceNetState.source_crash_handler_get_mod_cause_state'
TESTS = [
    'test_c08_crash_handler_get_mod_cause_registration',
    'test_all_c08_crash_handler_get_mod_cause_input_evidence_is_exact',
    'test_crash_handler_get_mod_cause_state',
    'test_reference_graph_and_actual_c08_crash_handler_get_mod_cause'
]
# The slice sources the N2661 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/net/CrashHandler.java',
]
DECL = '    public static @Nullable LoadedMod getModCause(Throwable e){'
FORMULA = '                            return mod;'
EXACT_EXPRS = [
    '    public static @Nullable LoadedMod getModCause(Throwable e){',
    '        if(Vars.mods == null) return null;',
    '            for(var element : e.getStackTrace()){',
    '                String name = element.getClassName();',
    '                if(!name.matches("(mindustry|arc|java|javax|sun|jdk)\\\\..*")){',
    '                    for(var mod : mods.list()){',
    '                        if(mod.meta.main != null && getMatches(mod.meta.main, name) > 0){',
    '                            return mod;',
    '        return null;',
    'public class CrashHandler{',
]
JAVA_METHOD = 'CrashHandler.getModCause(Throwable)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'CrashHandler.getModCause(Throwable) Windows Godot proof -- debt in GOAL.md section 5: the N2661 proof runs headless on Linux here and waits for a Windows Godot run.',
    'CrashHandler.getModCause(Throwable) is CLEAN, verified by the main thread (2026-12-10, HEAD 46d47f99): java_method 0-hit (whitespace-normalized, "(" terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B10): the frame supplies mods_present (Vars.mods != null), the precomputed stack-trace entries (each {"class_name": String, "file_name": String-or-null}) and the mod list in mods.list() order (each {"name": String, "main": String-or-null}); GD returns the matching mod NAME, not a LoadedMod object. The live Vars.mods list and the Throwable stack trace are not modeled in GD.',
    'Bundled-slice note: this script registers ONLY CrashHandler.getModCause(Throwable). The other four methods of the N2661 bundle have their own register scripts and merge into the SAME N2661 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'getModCause calls getMatches (CrashHandler.java:127) -- GD calls the new source_crash_handler_get_matches_state in the same slice and file, never Java. The try/catch(Throwable ignored){} (CrashHandler.java:135) is not modeled: no frame operation throws. The .js branch (CrashHandler.java:129) is an else-if on the first if, so it runs whenever the main-match leg did not return -- GD mirrors the if/elif shape exactly.',
]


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
        'mods_present': a('bool', '        if(Vars.mods == null) return null;', 'Whether Vars.mods exists (CrashHandler.java:121): the frame model of the null guard -- false means no mod list, so GD returns null without scanning.'),
        'stack_trace': a('Array', '            for(var element : e.getStackTrace()){', 'The precomputed stack-trace entries (CrashHandler.java:123), each {"class_name": String, "file_name": String-or-null}: the frame model of Throwable.getStackTrace(), since no live Throwable exists in GD.'),
        'mods': a('Array', '                    for(var mod : mods.list()){', 'The precomputed mod list in mods.list() order (CrashHandler.java:126), each {"name": String, "main": String-or-null}: the frame model of the loaded mods; first match wins.'),
    }
    method_outputs = {
        'mod': a('Variant', FORMULA, 'mod (CrashHandler.java:128): the NAME of the first mod whose main matches a non-system class (getMatches > 0) or whose name prefixes a .js file name, or null when no mod matches (CrashHandler.java:136).'),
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
        ('N2661', OWNER, 'source_crash_handler_get_mod_cause_state', JAVA_FILE, 'mindustry.net.CrashHandler', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed CrashHandler.getModCause(Throwable) state from CrashHandler.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed CrashHandler.getModCause(Throwable) state from CrashHandler.java.'))
        all_names.extend(names)

    # The N2661 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2661', {})
    source_symbols.upsert_source_slice(GODOT, 'N2661', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.net.CrashHandler'),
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

"""CrashHandler.handle(Throwable,Cons<File>) register (N2907, C8-48 SLOT-C1, canonical-only).

Descriptor frame: System.exit is an op descriptor only, the proof never exits. Log.err(exception) throwing falls back to exception.printStackTrace(); settings.manualSave() errors are swallowed; username anuke with a non-steam modifier exits 1 before version load, report write and net.dispose (custom builds get no crash log), and a null username NPEs into the outer death catch, which prints and still exits 1 at the end. Version properties load only when Version.number == 0: type is assigned before number parses, modifier before build, build before revision, so a parse failure keeps the fields already assigned; a dotted build splits on the dot (trailing empty segments dropped, extra segments ignored), a plain build goes through Strings.canParseInt, whose arc parseInt returns Integer.MIN_VALUE on failure, so "-2147483648" itself is unparseable and becomes -1. The report file is mkdirs then writeString(createReport) then writeListener, all in one try: a listener throw still logs Failed to save local crash report. net.dispose errors are swallowed and the final System.exit(1) is unconditional.
FREE-check at HEAD 72559c33: ledger 2370 / registry 23976 before slice, N2907 free, planned files absent, GD symbols 0-hit, java_method exact/prefix 0-hit, distinctive body literals 0-hit in exact_exprs (generic try/catch lines owned by N2734/N2754/N2759/N2768/N2788/N2807/N2839/N2841/N2852/N2855/N2858 and e.printStackTrace(); owned N2774/N2839, deferred not re-claimed; the OS.username.equals("anuke") fragment inside a different line owned by N2738 is not a decl+body twin). Canonical-only: java_source is net/, no /type/, mirror contracts untouched at 127. GD home SourceNetState; createReport/log/handle inserted before get_mod_cause and writeException after get_matches, Java order. Draft lines match upstream.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/CrashHandler.java'
PROOF = '/root/C08CrashHandlerHandleProof'
OWNER = 'SourceNetState.source_crash_handler_handle_state'
PREFIX = 'source_crash_handler_handle_state'
TESTS = ['test_c08_crash_handler_handle_registration', 'test_all_c08_crash_handler_handle_input_evidence_is_exact', 'test_crash_handler_handle_state', 'test_reference_graph_and_actual_c08_crash_handler_handle']
SLICE_SOURCES = ['core/src/mindustry/net/CrashHandler.java']
EXACT_EXPRS = ['    public static void handle(Throwable exception, Cons<File> writeListener){', '                Log.err(exception);', '                exception.printStackTrace();', '                settings.manualSave();', '            if(OS.username.equals("anuke") && !"steam".equals(Version.modifier)){', '                System.exit(1);', '            if(Version.number == 0){', '                    ObjectMap<String, String> map = new ObjectMap<>();', '                    PropertiesUtils.load(map, new InputStreamReader(CrashHandler.class.getResourceAsStream("/version.properties")));', '                    Version.type = map.get("type");', '                    Version.number = Integer.parseInt(map.get("number"));', '                    Version.modifier = map.get("modifier");', '                    if(map.get("build").contains(".")){', '                        String[] split = map.get("build").split("\\\\.");', '                        Version.build = Integer.parseInt(split[0]);', '                        Version.revision = Integer.parseInt(split[1]);', '                        Version.build = Strings.canParseInt(map.get("build")) ? Integer.parseInt(map.get("build")) : -1;', '                    Log.err("Failed to parse version.");', '                File file = new File(OS.getAppDataDirectoryString(Vars.appName), "crashes/crash-report-" + new SimpleDateFormat("MM_dd_yyyy_HH_mm_ss").format(new Date()) + ".txt");', '                new Fi(OS.getAppDataDirectoryString(Vars.appName)).child("crashes").mkdirs();', '                new Fi(file).writeString(createReport(exception));', '                writeListener.get(file);', '                Log.err("Failed to save local crash report.", e);', '                net.dispose();', '            death.printStackTrace();', '        System.exit(1);']
JAVA_METHOD = 'CrashHandler.handle(Throwable,Cons<File>)'
JAVA_CLASS = 'mindustry.net.CrashHandler'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['CrashHandler.handle(Throwable,Cons<File>) Windows Godot proof -- debt in GOAL.md section 5: the N2907 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: System.exit is an op descriptor only, the proof never exits. Log.err(exception) throwing falls back to exception.printStackTrace(); settings.manualSave() errors are swallowed; username anuke with a non-steam modifier exits 1 before version load, report write and net.dispose (custom builds get no crash log), and a null username NPEs into the outer death catch, which prints and still exits 1 at the end. Version properties load only when Version.number == 0: type is assigned before number parses, modifier before build, build before revision, so a parse failure keeps the fields already assigned; a dotted build splits on the dot (trailing empty segments dropped, extra segments ignored), a plain build goes through Strings.canParseInt, whose arc parseInt returns Integer.MIN_VALUE on failure, so "-2147483648" itself is unparseable and becomes -1. The report file is mkdirs then writeString(createReport) then writeListener, all in one try: a listener throw still logs Failed to save local crash report. net.dispose errors are swallowed and the final System.exit(1) is unconditional.', 'FREE-check at HEAD 72559c33: ledger 2370 / registry 23976 before slice, N2907 free, planned files absent, GD symbols 0-hit, java_method exact/prefix 0-hit, distinctive body literals 0-hit in exact_exprs (generic try/catch lines owned by N2734/N2754/N2759/N2768/N2788/N2807/N2839/N2841/N2852/N2855/N2858 and e.printStackTrace(); owned N2774/N2839, deferred not re-claimed; the OS.username.equals("anuke") fragment inside a different line owned by N2738 is not a decl+body twin). Canonical-only: java_source is net/, no /type/, mirror contracts untouched at 127. GD home SourceNetState; createReport/log/handle inserted before get_mod_cause and writeException after get_matches, Java order. Draft lines match upstream.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'log_err_throws': a('bool', '                Log.err(exception);', 'Whether Log.err(exception) throws into the printStackTrace fallback.'),
        'manual_save_throws': a('bool', '                settings.manualSave();', 'Whether settings.manualSave() throws into its swallowed catch.'),
        'username': a('Variant', '            if(OS.username.equals("anuke") && !"steam".equals(Version.modifier)){', 'OS.username; null NPEs on equals into the outer death catch.'),
        'version_modifier': a('Variant', '            if(OS.username.equals("anuke") && !"steam".equals(Version.modifier)){', 'Version.modifier before any load; "steam" spares the anuke early exit.'),
        'version_type': a('Variant', '                    Version.type = map.get("type");', 'Version.type before any load.'),
        'version_number': a('int', '            if(Version.number == 0){', 'Version.number; 0 triggers the version.properties load.'),
        'version_build': a('int', '                        Version.build = Integer.parseInt(split[0]);', 'Version.build before any load.'),
        'version_revision': a('int', '                        Version.revision = Integer.parseInt(split[1]);', 'Version.revision before any load.'),
        'version_properties': a('Variant', '                    PropertiesUtils.load(map, new InputStreamReader(CrashHandler.class.getResourceAsStream("/version.properties")));', 'Loaded /version.properties map descriptor, or null when the resource is missing.'),
        'properties_load_throws': a('bool', '                    PropertiesUtils.load(map, new InputStreamReader(CrashHandler.class.getResourceAsStream("/version.properties")));', 'Whether PropertiesUtils.load throws before any field assignment.'),
        'app_data_directory': a('String', '                File file = new File(OS.getAppDataDirectoryString(Vars.appName), "crashes/crash-report-" + new SimpleDateFormat("MM_dd_yyyy_HH_mm_ss").format(new Date()) + ".txt");', 'OS.getAppDataDirectoryString(Vars.appName) result descriptor.'),
        'app_name': a('String', '                File file = new File(OS.getAppDataDirectoryString(Vars.appName), "crashes/crash-report-" + new SimpleDateFormat("MM_dd_yyyy_HH_mm_ss").format(new Date()) + ".txt");', 'Vars.appName passed to getAppDataDirectoryString.'),
        'date_string': a('String', '                File file = new File(OS.getAppDataDirectoryString(Vars.appName), "crashes/crash-report-" + new SimpleDateFormat("MM_dd_yyyy_HH_mm_ss").format(new Date()) + ".txt");', 'SimpleDateFormat MM_dd_yyyy_HH_mm_ss result descriptor in the file name.'),
        'report': a('String', '                new Fi(file).writeString(createReport(exception));', 'createReport(exception) callee result written to the report file.'),
        'write_failure_stage': a('String', '                Log.err("Failed to save local crash report.", e);', 'Where the save try throws: "", create_report, write_string or write_listener.'),
        'net_dispose_throws': a('bool', '                net.dispose();', 'Whether net.dispose() throws into its swallowed catch.')
    }
    method_outputs = {
        'ops': a('Array', '        System.exit(1);', 'Ordered ops: log/manual-save, optional early exit, version load, mkdirs/write/listener or save error, net dispose, final exit.'),
        'version_type': a('Variant', '                    Version.type = map.get("type");', 'Version.type after the call; assigned before number parses.'),
        'version_number': a('int', '                    Version.number = Integer.parseInt(map.get("number"));', 'Version.number after the call; unchanged when its parse throws.'),
        'version_modifier': a('Variant', '                    Version.modifier = map.get("modifier");', 'Version.modifier after the call; assigned before build parses.'),
        'version_build': a('int', '                        Version.build = Integer.parseInt(split[0]);', 'Version.build after the call; assigned before revision parses.'),
        'version_revision': a('int', '                        Version.revision = Integer.parseInt(split[1]);', 'Version.revision after the call.'),
        'report_path': a('Variant', '                File file = new File(OS.getAppDataDirectoryString(Vars.appName), "crashes/crash-report-" + new SimpleDateFormat("MM_dd_yyyy_HH_mm_ss").format(new Date()) + ".txt");', 'The crash-report file path, or null when an early exit or death preceded it.'),
        'exited_early': a('bool', '                System.exit(1);', 'Whether the anuke custom-build System.exit(1) fired.')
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
        ('N2907', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2907', {})
    source_symbols.upsert_source_slice(GODOT, 'N2907', dict(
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

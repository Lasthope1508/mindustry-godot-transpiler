"""CrashHandler.createReport(Throwable) register (N2907, C8-48 SLOT-C1, canonical-only).

Descriptor frame: writeException and getModCause are callee results (error text and cause descriptor); mods is null or the mods.list() descriptors filtered by shouldBeEnabled() && isSupported() in GD; the report-issue line needs mods non-null, list size 0 and Version.build != -1, while mods null renders <no mod init> with no Mods: prefix -- the two null legs differ. Date is the SimpleDateFormat("MMMM d, yyyy HH:mm:ss a", Locale.getDefault()) result descriptor, never wall-clock. GL line drops when graphics or GL version is null; the Android API level line also fires on iOS when app is present; memory is maxMemory()/1024/1024 integer division; patches join with the --- separator only when state and state.data are present and non-empty; the report always ends with a blank line pair plus the error text.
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
PROOF = '/root/C08CrashHandlerCreateReportProof'
OWNER = 'SourceNetState.source_crash_handler_create_report_state'
PREFIX = 'source_crash_handler_create_report_state'
TESTS = ['test_c08_crash_handler_create_report_registration', 'test_all_c08_crash_handler_create_report_input_evidence_is_exact', 'test_crash_handler_create_report_state', 'test_reference_graph_and_actual_c08_crash_handler_create_report']
SLICE_SOURCES = ['core/src/mindustry/net/CrashHandler.java']
EXACT_EXPRS = ['    public static String createReport(Throwable exception){', '        String error = writeException(exception);', '        LoadedMod cause = getModCause(exception);', '        String report = cause == null ? "Mindustry has crashed. How unfortunate.\\n" : "The mod \'" +  cause.meta.displayName + "\' (" + cause.name + ")" + " has caused Mindustry to crash.\\n";', '        if(mods != null && mods.list().size == 0 && Version.build != -1){', '            report += "Report this at " + Vars.reportIssueURL + "\\n\\n";', '        var enabledMods = mods == null ? null : mods.list().select(m -> m.shouldBeEnabled() && m.isSupported());', '        + "Version: " + Version.combined() + (Version.buildDate.equals("unknown") ? "" : " (Built " + Version.buildDate + ")") + (Vars.headless ? " (Server)" : "") + "\\n"', '        + "Date: " + new SimpleDateFormat("MMMM d, yyyy HH:mm:ss a", Locale.getDefault()).format(new Date()) + "\\n"', '        + "OS: " + OS.osName + (OS.osArchBits != null ? " x" + (OS.osArchBits) : "") + " (" + OS.osArch + ")\\n" +', '        (graphics == null || graphics.getGLVersion() == null ? "" : "GL Version: " + graphics.getGLVersion() + "\\n")', '        + ((OS.isAndroid || OS.isIos) && app != null ? "Android API level: " + Core.app.getVersion() + "\\n" : "")', '        + "Java Version: " + OS.javaVersion + "\\n"', '        + "Runtime Available Memory: " + (Runtime.getRuntime().maxMemory() / 1024 / 1024) + "mb\\n"', '        + "Cores: " + OS.cores + "\\n"', '        + (cause == null ? "" : "Likely Cause: " + cause.meta.displayName + " (" + cause.name + " v" + cause.meta.version + ")\\n")', '        + (enabledMods == null ? "<no mod init>" : "Mods: " + (enabledMods.isEmpty() ? "none (vanilla)" : enabledMods.toString(", ", mod -> mod.name + ":" + mod.meta.version))) + "\\n"', '        + (state != null && state.data != null && state.data.getPatches().size > 0 ? "Patches: \\n" + state.data.getPatches().toString("\\n---\\n", p -> p.patch) + "\\n" : "")', '        + "\\n\\n" + error;']
JAVA_METHOD = 'CrashHandler.createReport(Throwable)'
JAVA_CLASS = 'mindustry.net.CrashHandler'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['CrashHandler.createReport(Throwable) Windows Godot proof -- debt in GOAL.md section 5: the N2907 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: writeException and getModCause are callee results (error text and cause descriptor); mods is null or the mods.list() descriptors filtered by shouldBeEnabled() && isSupported() in GD; the report-issue line needs mods non-null, list size 0 and Version.build != -1, while mods null renders <no mod init> with no Mods: prefix -- the two null legs differ. Date is the SimpleDateFormat("MMMM d, yyyy HH:mm:ss a", Locale.getDefault()) result descriptor, never wall-clock. GL line drops when graphics or GL version is null; the Android API level line also fires on iOS when app is present; memory is maxMemory()/1024/1024 integer division; patches join with the --- separator only when state and state.data are present and non-empty; the report always ends with a blank line pair plus the error text.', 'FREE-check at HEAD 72559c33: ledger 2370 / registry 23976 before slice, N2907 free, planned files absent, GD symbols 0-hit, java_method exact/prefix 0-hit, distinctive body literals 0-hit in exact_exprs (generic try/catch lines owned by N2734/N2754/N2759/N2768/N2788/N2807/N2839/N2841/N2852/N2855/N2858 and e.printStackTrace(); owned N2774/N2839, deferred not re-claimed; the OS.username.equals("anuke") fragment inside a different line owned by N2738 is not a decl+body twin). Canonical-only: java_source is net/, no /type/, mirror contracts untouched at 127. GD home SourceNetState; createReport/log/handle inserted before get_mod_cause and writeException after get_matches, Java order. Draft lines match upstream.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'error': a('String', '        String error = writeException(exception);', 'writeException(exception) callee result text.'),
        'cause': a('Variant', '        LoadedMod cause = getModCause(exception);', 'getModCause(exception) callee result: null or {display_name, name, version}.'),
        'mods': a('Variant', '        var enabledMods = mods == null ? null : mods.list().select(m -> m.shouldBeEnabled() && m.isSupported());', 'Vars.mods: null or mod descriptors {name, version, should_be_enabled, is_supported} in mods.list() order.'),
        'version_build': a('int', '        if(mods != null && mods.list().size == 0 && Version.build != -1){', 'Version.build, read only when mods is non-null and its list is empty.'),
        'report_issue_url': a('String', '            report += "Report this at " + Vars.reportIssueURL + "\\n\\n";', 'Vars.reportIssueURL for the report-issue line.'),
        'version_combined': a('String', '        + "Version: " + Version.combined() + (Version.buildDate.equals("unknown") ? "" : " (Built " + Version.buildDate + ")") + (Vars.headless ? " (Server)" : "") + "\\n"', 'Version.combined() callee result.'),
        'build_date': a('String', '        + "Version: " + Version.combined() + (Version.buildDate.equals("unknown") ? "" : " (Built " + Version.buildDate + ")") + (Vars.headless ? " (Server)" : "") + "\\n"', 'Version.buildDate; "unknown" drops the Built suffix.'),
        'headless': a('bool', '        + "Version: " + Version.combined() + (Version.buildDate.equals("unknown") ? "" : " (Built " + Version.buildDate + ")") + (Vars.headless ? " (Server)" : "") + "\\n"', 'Vars.headless; adds the (Server) suffix.'),
        'date_string': a('String', '        + "Date: " + new SimpleDateFormat("MMMM d, yyyy HH:mm:ss a", Locale.getDefault()).format(new Date()) + "\\n"', 'SimpleDateFormat MMMM d, yyyy HH:mm:ss a Locale.getDefault() result descriptor.'),
        'os_name': a('String', '        + "OS: " + OS.osName + (OS.osArchBits != null ? " x" + (OS.osArchBits) : "") + " (" + OS.osArch + ")\\n" +', 'OS.osName.'),
        'os_arch_bits': a('Variant', '        + "OS: " + OS.osName + (OS.osArchBits != null ? " x" + (OS.osArchBits) : "") + " (" + OS.osArch + ")\\n" +', 'OS.osArchBits: null drops the x<bits> segment.'),
        'os_arch': a('String', '        + "OS: " + OS.osName + (OS.osArchBits != null ? " x" + (OS.osArchBits) : "") + " (" + OS.osArch + ")\\n" +', 'OS.osArch.'),
        'graphics_present': a('bool', '        (graphics == null || graphics.getGLVersion() == null ? "" : "GL Version: " + graphics.getGLVersion() + "\\n")', 'graphics != null; absent graphics never evaluates the GL version.'),
        'gl_version': a('Variant', '        (graphics == null || graphics.getGLVersion() == null ? "" : "GL Version: " + graphics.getGLVersion() + "\\n")', 'graphics.getGLVersion() result: null drops the GL line.'),
        'is_android': a('bool', '        + ((OS.isAndroid || OS.isIos) && app != null ? "Android API level: " + Core.app.getVersion() + "\\n" : "")', 'OS.isAndroid.'),
        'is_ios': a('bool', '        + ((OS.isAndroid || OS.isIos) && app != null ? "Android API level: " + Core.app.getVersion() + "\\n" : "")', 'OS.isIos; iOS also prints the Android API level label.'),
        'app_present': a('bool', '        + ((OS.isAndroid || OS.isIos) && app != null ? "Android API level: " + Core.app.getVersion() + "\\n" : "")', 'app != null for the API level line.'),
        'app_version': a('Variant', '        + ((OS.isAndroid || OS.isIos) && app != null ? "Android API level: " + Core.app.getVersion() + "\\n" : "")', 'Core.app.getVersion() result for the API level line.'),
        'java_version': a('String', '        + "Java Version: " + OS.javaVersion + "\\n"', 'OS.javaVersion.'),
        'max_memory': a('int', '        + "Runtime Available Memory: " + (Runtime.getRuntime().maxMemory() / 1024 / 1024) + "mb\\n"', 'Runtime maxMemory bytes; divided by 1024 twice with integer truncation.'),
        'cores': a('int', '        + "Cores: " + OS.cores + "\\n"', 'OS.cores.'),
        'state_present': a('bool', '        + (state != null && state.data != null && state.data.getPatches().size > 0 ? "Patches: \\n" + state.data.getPatches().toString("\\n---\\n", p -> p.patch) + "\\n" : "")', 'state != null for the patches section.'),
        'state_data_present': a('bool', '        + (state != null && state.data != null && state.data.getPatches().size > 0 ? "Patches: \\n" + state.data.getPatches().toString("\\n---\\n", p -> p.patch) + "\\n" : "")', 'state.data != null, read only when state is present.'),
        'patches': a('Array', '        + (state != null && state.data != null && state.data.getPatches().size > 0 ? "Patches: \\n" + state.data.getPatches().toString("\\n---\\n", p -> p.patch) + "\\n" : "")', 'state.data.getPatches() patch strings in order.')
    }
    method_outputs = {
        'report': a('String', '        return report', 'The full crash report text.'),
        'report_issue_included': a('bool', '        if(mods != null && mods.list().size == 0 && Version.build != -1){', 'Whether the Report this at line was appended.'),
        'mods_size_evaluated': a('bool', '        if(mods != null && mods.list().size == 0 && Version.build != -1){', 'Whether mods.list().size was read; false when mods is null.'),
        'build_evaluated': a('bool', '        if(mods != null && mods.list().size == 0 && Version.build != -1){', 'Whether Version.build was read; only for a non-null empty mod list.'),
        'gl_evaluated': a('bool', '        (graphics == null || graphics.getGLVersion() == null ? "" : "GL Version: " + graphics.getGLVersion() + "\\n")', 'Whether graphics.getGLVersion() was evaluated; false without graphics.'),
        'patches_evaluated': a('bool', '        + (state != null && state.data != null && state.data.getPatches().size > 0 ? "Patches: \\n" + state.data.getPatches().toString("\\n---\\n", p -> p.patch) + "\\n" : "")', 'Whether getPatches() was read; only with state and state.data present.')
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

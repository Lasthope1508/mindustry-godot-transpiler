"""Pinned String(char[]) prerequisite: exact UTF-16 units and defensive copies."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'
FIXTURE = ROOT / 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_string_reference/String.java'
PIN = '06b3373be9643b9711acb19845164b30b00f3558f8f2775b685b634d755f25bd'
PROOF = 'tools/runtime_proofs/JavaStringReferenceProof.gd'


class JavaStringReferenceTests(unittest.TestCase):
    def compiler(self):
        self.assertIsNotNone(importlib.util.find_spec('mindustry_port.string_references'))
        from mindustry_port import string_references
        return string_references

    def test_source_authority_is_exact_and_zero_credit(self):
        compiler = self.compiler()
        authority = compiler.source_authority()
        self.assertEqual(authority['source_sha256'], PIN)
        self.assertEqual(authority['constructors'], ['([C)'])
        self.assertEqual(authority['selected_getter'], 'toCharArray()')
        self.assertTrue(authority['final'])
        self.assertEqual(hashlib.sha256(FIXTURE.read_bytes().replace(b'\r\n', b'\n')).hexdigest(), PIN)
        self.assertEqual(compiler.CONSTRUCTOR, 'java.lang.String.<init>(char[])')

    def test_string_adapter_and_closed_equals_enrollment_exist(self):
        self.assertTrue((PROJECT / 'src/runtime/java_references/StringReference.gd').is_file())
        cohort = (PROJECT / 'src/generated/value_dispatch/JavaEqualsCohort.gd').read_text(encoding='utf8')
        self.assertIn('java_references/StringReference.gd', cohort)
        self.assertIn('StringRef', cohort)

    def test_native_exact_utf16_proof(self):
        self.assertTrue((PROJECT / PROOF).is_file(), 'actual String proof missing')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'actual engine required; never skip')
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(('127.0.0.1', 7777)), 0, 'TCP7777 owned; never touch another runtime')

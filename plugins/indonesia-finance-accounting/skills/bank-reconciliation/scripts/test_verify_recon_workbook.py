#!/usr/bin/env python3

import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from verify_recon_workbook import sha256, validate


WORKBOOK = '''<?xml version="1.0"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Summary" sheetId="1" r:id="rId1"/><sheet name="Internal Data" sheetId="2" r:id="rId2"/><sheet name="BCA" sheetId="3" r:id="rId3"/></sheets><pivotCaches><pivotCache cacheId="57" r:id="rId4"/></pivotCaches></workbook>'''
WORKBOOK_RELS = '''<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Target="worksheets/sheet2.xml"/><Relationship Id="rId3" Target="worksheets/sheet3.xml"/><Relationship Id="rId4" Target="pivotCache/pivotCacheDefinition1.xml"/></Relationships>'''
SUMMARY = '''<?xml version="1.0"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData><row r="1"><c r="A1"><v>100</v></c><c r="B1"><v>50</v></c><c r="C1"><v>20</v></c><c r="D1"><v>130</v></c></row><row r="2"><c r="G2"><v>100</v></c></row></sheetData></worksheet>'''
INTERNAL = '''<?xml version="1.0"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData><row r="4"><c r="A4" t="inlineStr"><is><t>Settlement Date</t></is></c></row><row r="5"><c r="A5" t="inlineStr"><is><t>2026-07-24</t></is></c><c r="G5"><v>100</v></c></row></sheetData><autoFilter ref="A4:L5"/></worksheet>'''
BCA = '''<?xml version="1.0"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData><row r="6"><c r="A6" t="inlineStr"><is><t>2026-07-24</t></is></c><c r="C6"><f>1+1</f><v>2</v></c><c r="D6"><f>1+1</f><v>2</v></c><c r="I6"><f>1+1</f><v>2</v></c></row></sheetData><autoFilter ref="A5:J6"/></worksheet>'''
SHEET1_RELS = '''<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="../pivotTables/pivotTable1.xml"/></Relationships>'''
PIVOT_TABLE = '''<?xml version="1.0"?><pivotTableDefinition xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" name="PivotTable1" cacheId="57"><location ref="A3:G9"/><pivotFields count="12"/></pivotTableDefinition>'''
PIVOT_CACHE = '''<?xml version="1.0"?><pivotCacheDefinition xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" r:id="rId1" recordCount="1"><cacheSource type="worksheet"><worksheetSource ref="A4:L5" sheet="Internal Data"/></cacheSource><cacheFields count="12"/></pivotCacheDefinition>'''
CACHE_RELS = '''<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="pivotCacheRecords1.xml"/></Relationships>'''
RECORDS = '''<?xml version="1.0"?><pivotCacheRecords xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="1"><r/></pivotCacheRecords>'''


def build_fixture(path: Path, *, pivot_ref="A4:L5", formulas=True, relationship=True, error=False, balance_valid=True):
    internal = INTERNAL
    if error:
        internal = internal.replace('<c r="G5"><v>100</v></c>', '<c r="G5" t="e"><v>#REF!</v></c>')
    bca = BCA
    if not formulas:
        bca = bca.replace('<f>1+1</f>', '')
    cache = PIVOT_CACHE.replace('ref="A4:L5"', f'ref="{pivot_ref}"')
    summary = SUMMARY if balance_valid else SUMMARY.replace('<c r="D1"><v>130</v></c>', '<c r="D1"><v>129</v></c>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("xl/workbook.xml", WORKBOOK)
        archive.writestr("xl/_rels/workbook.xml.rels", WORKBOOK_RELS)
        archive.writestr("xl/worksheets/sheet1.xml", summary)
        archive.writestr("xl/worksheets/sheet2.xml", internal)
        archive.writestr("xl/worksheets/sheet3.xml", bca)
        if relationship:
            archive.writestr("xl/worksheets/_rels/sheet1.xml.rels", SHEET1_RELS)
        archive.writestr("xl/pivotTables/pivotTable1.xml", PIVOT_TABLE)
        archive.writestr("xl/pivotCache/pivotCacheDefinition1.xml", cache)
        archive.writestr("xl/pivotCache/_rels/pivotCacheDefinition1.xml.rels", CACHE_RELS)
        archive.writestr("xl/pivotCache/pivotCacheRecords1.xml", RECORDS)


def manifest(template: Path):
    return {
        "report_date":"2026-07-20",
        "timezone":"Asia/Jakarta",
        "output_format":"xlsx",
        "sources":[
            {"role":"fixture_template","path":str(template),"sha256":sha256(template)}
        ],
        "data_expectations":[
            {"sheet":"Internal Data","first_data_row":5,"last_data_row":5,"key_column":"A","expected_row_count":1,"amount_column":"G","expected_total":"100"},
            {"sheet":"BCA","first_data_row":6,"last_data_row":6,"key_column":"A","expected_row_count":1}
        ],
        "formula_expectations":[
            {"sheet":"BCA","columns":["C","D","I"],"first_row":6,"last_row":6,"min_coverage":1.0}
        ],
        "filter_expectations":[{"sheet":"BCA","ref":"A5:J6"}],
        "error_scan_ranges":[{"sheet":"Internal Data","range":"A1:L5"},{"sheet":"BCA","range":"A1:J6"}],
        "pivot":{"expected_table_count":1,"expected_cache_count":1,"source_sheet":"Internal Data","source_ref":"A4:L5","require_refreshed_records":True},
        "summary_expectations":[{"sheet":"Summary","cell":"G2","expected_value":"100"}],
        "balance_expectations":[{"sheet":"Summary","opening_cell":"A1","credit_cell":"B1","debit_cell":"C1","closing_cell":"D1","tolerance":"0.01"}]
    }


class WorkbookValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.template = self.root / "template.xlsx"
        build_fixture(self.template)

    def tearDown(self):
        self.temp.cleanup()

    def validate_fixture(self, **kwargs):
        output = self.root / "output.xlsx"
        build_fixture(output, **kwargs)
        return validate(self.template, output, manifest(self.template))

    def test_valid_workbook_passes(self):
        self.assertTrue(self.validate_fixture()["pass"])

    def test_stale_pivot_source_fails(self):
        result = self.validate_fixture(pivot_ref="A4:L4")
        self.assertFalse(result["checks"]["pivot_sources_current"])

    def test_removed_formulas_fail(self):
        result = self.validate_fixture(formulas=False)
        self.assertFalse(result["checks"]["formula_coverage_valid"])

    def test_active_formula_error_fails(self):
        result = self.validate_fixture(error=True)
        self.assertFalse(result["checks"]["active_ranges_error_free"])

    def test_missing_pivot_relationship_fails(self):
        result = self.validate_fixture(relationship=False)
        self.assertFalse(result["checks"]["pivot_relationships_valid"])

    def test_statement_balance_failure_fails(self):
        result = self.validate_fixture(balance_valid=False)
        self.assertFalse(result["checks"]["statement_balances_valid"])

    def test_incomplete_manifest_fails(self):
        output = self.root / "output.xlsx"
        build_fixture(output)
        incomplete = manifest(self.template)
        incomplete["sources"] = []
        result = validate(self.template, output, incomplete)
        self.assertFalse(result["checks"]["manifest_schema_valid"])


if __name__ == "__main__":
    unittest.main()

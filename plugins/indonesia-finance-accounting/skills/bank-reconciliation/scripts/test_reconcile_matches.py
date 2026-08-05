#!/usr/bin/env python3

import unittest

from reconcile_matches import reconcile


class ReconcileMatchesTests(unittest.TestCase):
    def test_exact_match_and_difference(self):
        result = reconcile({
            "internal": [
                {"row_id":"I1","settlement_id":"ms_exact","sof":"BCA","amount":"100"},
                {"row_id":"I2","settlement_id":"ms_diff","sof":"BCA","amount":"200"},
            ],
            "banks": {"BCA": [
                {"row_id":"B1","description":"pay ms_exact","debit":"100","credit":"0"},
                {"row_id":"B2","description":"pay ms_diff","debit":"525","credit":"0"},
            ]},
        })
        statuses = {row["row_id"]: row["status"] for row in result["internal_results"]}
        self.assertEqual(statuses["I1"], "Match")
        self.assertEqual(statuses["I2"], "Different Rp325")

    def test_duplicate_bank_candidates_require_review(self):
        result = reconcile({
            "internal": [{"row_id":"I1","settlement_id":"ms_dup","sof":"BNI","amount":"100"}],
            "banks": {"BNI": [
                {"row_id":"B1","description":"ms_dup","debit":"100"},
                {"row_id":"B2","description":"ms_dup","debit":"100"},
            ]},
        })
        self.assertEqual(result["internal_results"][0]["status"], "Review")

    def test_unique_nobu_window_matches(self):
        result = reconcile({
            "internal": [{"row_id":"I1","batch_id":"FS 1","sof":"NOBU","amount":"100"}],
            "banks": {"NOBU": [
                {"row_id":"N1","description":"BI FAST OUT A","debit":"40"},
                {"row_id":"N2","description":"BIAYA TRANSFER","debit":"5"},
                {"row_id":"N3","description":"BI FAST OUT B","debit":"60"},
            ]},
        })
        self.assertEqual(result["internal_results"][0]["status"], "Match")
        self.assertEqual(result["internal_results"][0]["bank_row_ids"], ["N1", "N3"])

    def test_multiple_nobu_windows_require_review(self):
        result = reconcile({
            "internal": [{"row_id":"I1","batch_id":"FS 1","sof":"NOBU","amount":"100"}],
            "banks": {"NOBU": [
                {"row_id":"N1","description":"BI FAST OUT A","debit":"50"},
                {"row_id":"N2","description":"BI FAST OUT B","debit":"50"},
                {"row_id":"N3","description":"BI FAST OUT C","debit":"50"},
            ]},
        })
        self.assertEqual(result["internal_results"][0]["status"], "Review")
        self.assertEqual(len(result["internal_results"][0]["candidate_windows"]), 2)

    def test_danamon_amount_only_is_review(self):
        result = reconcile({
            "internal": [{"row_id":"I1","settlement_id":"ms_hidden","sof":"DANAMON","amount":"100"}],
            "banks": {"DANAMON": [
                {"row_id":"D1","description":"BI FAST TRF itr something","debit":"100"}
            ]},
        })
        self.assertEqual(result["internal_results"][0]["status"], "Review")

    def test_credit_is_not_a_match(self):
        result = reconcile({
            "internal": [{"row_id":"I1","settlement_id":"ms_credit","sof":"BNI","amount":"100"}],
            "banks": {"BNI": [
                {"row_id":"B1","description":"ms_credit","debit":"0","credit":"100"}
            ]},
        })
        self.assertEqual(result["internal_results"][0]["status"], "Open")


if __name__ == "__main__":
    unittest.main()

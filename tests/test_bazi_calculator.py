#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regression tests for scripts/bazi_calculator.py.

Run from the repository root:
    python3 -m unittest discover -s tests -v
"""

import json
import subprocess
import sys
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from bazi_calculator import (  # noqa: E402
    bazi_pai_pan,
    calc_true_solar_datetime,
    calc_xiaoyun,
    is_china_dst,
)


class TestChinaDst(unittest.TestCase):
    def test_dst_period_applies(self):
        self.assertTrue(is_china_dst(datetime(1990, 5, 20, 14, 30), "北京"))
        self.assertTrue(is_china_dst(datetime(1988, 8, 8, 8, 8), "上海"))

    def test_outside_dst_period(self):
        self.assertFalse(is_china_dst(datetime(1990, 1, 20, 14, 30), "北京"))
        self.assertFalse(is_china_dst(datetime(1992, 5, 20, 14, 30), "北京"))
        self.assertFalse(is_china_dst(datetime(1985, 5, 20, 14, 30), "北京"))

    def test_hong_kong_macau_excluded(self):
        self.assertFalse(is_china_dst(datetime(1990, 5, 20, 14, 30), "香港"))
        self.assertFalse(is_china_dst(datetime(1990, 5, 20, 14, 30), "澳门"))


class TestTrueSolarTime(unittest.TestCase):
    def test_beijing_longitude_shifts_back(self):
        dt = calc_true_solar_datetime(datetime(2000, 1, 1, 12, 0), 116.40)
        # (116.40 - 120) * 4 = -14.4 minutes
        self.assertEqual((dt.hour, dt.minute), (11, 45))

    def test_reference_longitude_unchanged(self):
        dt = calc_true_solar_datetime(datetime(2000, 1, 1, 12, 0), 120.0)
        self.assertEqual((dt.hour, dt.minute), (12, 0))


class TestXiaoyun(unittest.TestCase):
    def test_yang_year_male_forward(self):
        result = calc_xiaoyun("甲子", "男", "甲", 3)
        self.assertEqual([r["干支"] for r in result], ["乙丑", "丙寅", "丁卯"])

    def test_yang_year_female_backward(self):
        result = calc_xiaoyun("甲子", "女", "甲", 3)
        self.assertEqual([r["干支"] for r in result], ["癸亥", "壬戌", "辛酉"])

    def test_yin_year_female_forward(self):
        result = calc_xiaoyun("甲子", "女", "乙", 3)
        self.assertEqual([r["干支"] for r in result], ["乙丑", "丙寅", "丁卯"])


class TestBaziPaiPan(unittest.TestCase):
    def test_dst_chart_regression(self):
        # 1990-05-20 14:30 Beijing falls in the 1990 DST period, so the
        # chart is cast from 13:30 standard time / ~13:15 true solar time.
        result = bazi_pai_pan(1990, 5, 20, 14, 30, "男", "北京")
        self.assertTrue(result["dst_applied"])
        self.assertEqual(
            result["pillars"],
            {"年柱": "庚午", "月柱": "辛巳", "日柱": "乙酉", "时柱": "癸未"},
        )

    def test_winter_chart_no_dst(self):
        result = bazi_pai_pan(2000, 1, 1, 12, 0, "男", "北京",
                               use_true_solar=False)
        self.assertFalse(result["dst_applied"])
        self.assertEqual(
            result["pillars"],
            {"年柱": "己卯", "月柱": "丙子", "日柱": "戊午", "时柱": "戊午"},
        )

    def test_late_zi_hour_rolls_to_next_day(self):
        late = bazi_pai_pan(2024, 1, 15, 23, 30, "女", "杭州",
                             use_true_solar=False)
        next_day = bazi_pai_pan(2024, 1, 16, 12, 0, "女", "杭州",
                                 use_true_solar=False)
        self.assertTrue(late["zi_hour_next_day"])
        self.assertEqual(late["pillars"]["日柱"], next_day["pillars"]["日柱"])
        self.assertEqual(late["pillars"]["时柱"], "丙子")

    def test_result_structure(self):
        result = bazi_pai_pan(1988, 8, 8, 8, 8, "女", "上海")
        for key in ("pillars", "tiangan", "dizhi", "cangan", "da_yun",
                    "xiao_yun", "liu_nian", "wuxing_stat", "qiyun"):
            self.assertIn(key, result)
        self.assertEqual(len(result["xiao_yun"]), 12)
        self.assertTrue(result["da_yun"])


class TestCli(unittest.TestCase):
    def test_cli_json_output(self):
        script = Path(__file__).resolve().parents[1] / "scripts" / "bazi_calculator.py"
        proc = subprocess.run(
            [sys.executable, str(script),
             "--year", "1990", "--month", "5", "--day", "20",
             "--hour", "14", "--minute", "30",
             "--gender", "男", "--city", "北京", "--format", "json"],
            capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["pillars"]["年柱"], "庚午")
        self.assertTrue(data["dst_applied"])


if __name__ == "__main__":
    unittest.main()

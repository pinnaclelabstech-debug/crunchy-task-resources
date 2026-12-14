"""The provided test suite for sales_report.py.

Two of these tests fail on the code as handed to you. That is on purpose:
each one points at a bug. Two more bugs are NOT covered by any test here.
You have to find those by reading the code and running it on real data.

When you have finished, every test in this file must pass, unchanged.
You may add tests of your own (please do), in a separate file.
"""
from datetime import date

import pytest

import sales_report as sr

SAMPLE = "data/orders_sample.csv"
MARCH_START = date(2026, 3, 1)
MARCH_END = date(2026, 3, 31)


@pytest.fixture(autouse=True)
def _log_to_tmp(tmp_path, monkeypatch):
    monkeypatch.setattr(sr, "LOG_PATH", str(tmp_path / "test.log"), raising=False)


@pytest.fixture
def orders():
    return sr.load_orders(SAMPLE)


def test_load_orders_reads_every_row(orders):
    assert len(orders) == 12


def test_prices_with_thousands_separator_are_parsed(orders):
    power_bank = [o for o in orders if o["product"] == "Power bank 10000mAh"][0]
    assert power_bank["unit_price"] == 1199.0


@pytest.mark.parametrize("text,expected", [
    ("145", 145.0), ("1,199", 1199.0), ("Rs.310", 310.0), ("₹ 99", 99.0), ("", 0.0),
])
def test_parse_amount(text, expected):
    assert sr.parse_amount(text) == expected


def test_parse_iso_date():
    assert sr.parse_date("2026-03-14") == date(2026, 3, 14)


def test_line_total_without_discount(orders):
    usb = [o for o in orders if o["order_id"] == "A003"][0]
    assert sr.line_total(usb) == 747.0


def test_line_total_with_bulk_discount(orders):
    paper = [o for o in orders if o["order_id"] == "A002"][0]
    assert sr.line_total(paper) == 3348.0  # 310 x 12 = 3720, less 10%


def test_filter_by_date_includes_both_ends(orders):
    march = sr.filter_by_date(orders, MARCH_START, MARCH_END)
    assert len(march) == 10
    assert {o["order_id"] for o in march} >= {"A001", "A008", "A009"}


def test_totals_by_product(orders):
    totals = sr.totals_by_product(orders)
    assert totals["A4 paper ream"] == {"quantity": 12, "revenue": 3348.0}
    assert totals["Masala chai 250g"] == {"quantity": 3, "revenue": 435.0}


def test_top_products(orders):
    best = sr.top_products(orders, 3, exclude=[])
    assert best == [("A4 paper ream", 3348.0), ("Power bank 10000mAh", 1199.0), ("LED bulb 9W", 891.0)]


def test_daily_summary_first_day(orders):
    days = sr.daily_summary(orders)
    assert days[0] == ("2026-02-28", 1, 150.0)
    assert days[1] == ("2026-03-01", 2, 410.0)


def test_gst_breakup_stationery(orders):
    gst = sr.gst_breakup(orders)
    assert gst["stationery"] == {"taxable": 3728.0, "gst": 447.36}


def test_order_totals_include_gst_and_discount_once(orders):
    totals = sr.order_totals(orders)
    assert totals["A001"] == 438.9      # 290 x 1.05 + 120 x 1.12
    assert totals["A002"] == 3749.76    # 3348 x 1.12


def test_returning_customers(orders):
    assert sr.returning_customers(orders) == ["C01", "C02", "C03"]


def test_payment_mix(orders):
    assert sr.payment_mix(orders) == {"UPI": 50.0, "CARD": 16.7, "CASH": 33.3}


def test_export_report_writes_every_section(orders, tmp_path):
    out = tmp_path / "report.csv"
    sr.export_report(str(out), orders, MARCH_START, MARCH_END)
    sections = {line.split(",")[0] for line in out.read_text(encoding="utf-8").splitlines()[1:]}
    assert sections == {"day", "top_product", "also_selling", "gst", "payment_mix", "returning_customers"}

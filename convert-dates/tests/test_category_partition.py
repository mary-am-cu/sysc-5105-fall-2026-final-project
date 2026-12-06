import pytest
import datetime

from dateformat import DateFormat


"""

Characteristics  |                 Blocks
----------------------------------------------------------------------------------
Year             | A1: < 1, A2: 1 ≤ year ≤ 9999, A3: > 9999
Leap year?       | B1: Yes, B2: No
Month            | C1: < 1, C2: 2, C3: {4, 6, 9, 11}; C4: {1, 3, 5, 7, 8, 10, 12}; C5: > 12
Day              | D1: < 1, D2: = 1, D3: 1 < day < L, D4: = L, D5: > L
                 |
Match format?    | E1: Yes, E2: No
                 |
24-hour format   | F1: Yes, F2: No
Hour (24h)       | G1: < 0, G2: 0 =< hour =< 23, G3: > 23
Hour (12h)       | H1: < 1, H2: 1 =< hour =< 12, H3: > 12
Minute           | I1: < 0, I2: 0 =< minute =< 59, I3: > 59
Second           | J1: < 0, J2: 0 =< second =< 59, J3: > 59
PM (12-hour)?    | K1: Yes, K2: No
----------------------------------------------------------------------------------
L = last valid day of the given month and year.

Constraints:
- [Errors]: A1, A3, C1, C5, D1, D5, E2, G1, G3, H1, H3, I1, I3, J1, J3 -> test separately. 
- Assess day blocks only for a valid year and month.
- Leap year only applies and is determined by valid years (A2).
- February: L = 29 for leap years, otherwise 28.
- For C3, L = 30; for C4, L = 31.
- G blocks apply only to F1 blocks.
- H and K blocks apply only to F2 blocks.
- AM/PM is required for the selected 12-hour format.
- Assess numeric components only after format matching succeeds.

Selection:
- Dates: cover all 18 feasible non-error frames (ACoC).
- Times: cover all 3 feasible non-error frames (ACoC).
  E1 (format matches) is implicit in each valid time frame.
- Include extra boundary values within existing frames.

"""

date_cases = [
    # Input string, expected (year, month, day).
    pytest.param("02-01-1704", (1704, 2, 1),  id="(A2, B1, C2, D2, E1)"),
    pytest.param("02-02-1704", (1704, 2, 2),  id="(A2, B1, C2, D3, E1)"),
    pytest.param("02-29-1704", (1704, 2, 29), id="(A2, B1, C2, D4, E1)"),

    pytest.param("04-01-2004", (2004, 4, 1),  id="(A2, B1, C3, D2, E1)"),
    pytest.param("04-02-2004", (2004, 4, 2),  id="(A2, B1, C3, D3, E1)"),
    pytest.param("04-30-2004", (2004, 4, 30), id="(A2, B1, C3, D4, E1)"),

    pytest.param("05-01-2620", (2620, 5, 1),  id="(A2, B1, C4, D2, E1)"),
    pytest.param("05-02-2620", (2620, 5, 2),  id="(A2, B1, C4, D3, E1)"),
    pytest.param("05-31-2620", (2620, 5, 31), id="(A2, B1, C4, D4, E1)"),

    pytest.param("02-01-1603", (1603, 2, 1),  id="(A2, B2, C2, D2, E1)"),
    pytest.param("02-02-1603", (1603, 2, 2),  id="(A2, B2, C2, D3, E1)"),
    pytest.param("02-28-1603", (1603, 2, 28), id="(A2, B2, C2, D4, E1)"),

    pytest.param("06-01-2010", (2010, 6, 1),  id="(A2, B2, C3, D2, E1)"),
    pytest.param("06-02-2010", (2010, 6, 2),  id="(A2, B2, C3, D3, E1)"),
    pytest.param("06-30-2010", (2010, 6, 30), id="(A2, B2, C3, D4, E1)"),

    pytest.param("08-01-2307", (2307, 8, 1),  id="(A2, B2, C4, D2, E1)"),
    pytest.param("08-02-1970", (1970, 8, 2),  id="(A2, B2, C4, D3, E1)"),
    pytest.param("08-31-2307", (2307, 8, 31), id="(A2, B2, C4, D4, E1)"),

    # Additional boundary checks
    pytest.param("01-01-0001", (1, 1, 1),     id="(A2, B2, C4, D2, E1)"),
    pytest.param("12-31-9999", (9999, 12, 31),id="(A2, B2, C4, D4, E1)"),

    # [Errors] checks
    pytest.param("02-01-0000", None,          id="A1 [Error]"),
    pytest.param("02-01-10000", None,         id="A3 [Error]"),

    pytest.param("00-01-1704", None,          id="C1 [Error]"),
    pytest.param("13-01-1704", None,          id="C5 [Error]"),

    pytest.param("08-00-2307", None,          id="D1 [Error]"),
    pytest.param("08-32-2307", None,          id="D5 [Error] - day 32"),
    pytest.param("04-31-2025", None,          id="D5 [Error] - April 31"),
    pytest.param("02-29-2025", None,          id="D5 [Error] - non-leap February 29"),
    pytest.param("02-30-2024", None,          id="D5 [Error] - leap February 30"),

    pytest.param("08/31/2307", None,          id="E2 [Error] - wrong separator"),
]

time_cases = [
    # Source format, input string, expected (hour, minute, second).
    pytest.param("hh:mm:ss", "10:30:30", (10, 30, 30),      id="(F1, G2, N/A, I2, J2, N/A)"),
    pytest.param("hh:mm:ss", "00:00:00", (0, 0, 0),         id="(F1, G2, N/A, I2, J2, N/A)"),
    pytest.param("hh:mm:ss", "12:00:00", (12, 0, 0),        id="(F1, G2, N/A, I2, J2, N/A)"),
    pytest.param("hh:mm:ss", "23:59:59", (23, 59, 59),      id="(F1, G2, N/A, I2, J2, N/A)"),

    pytest.param("hh:mm:sspm", "03:30:30pm", (15, 30, 30),  id="(F2, N/A, H2, I2, J2, K1)"),
    pytest.param("hh:mm:sspm", "03:30:30am", (3, 30, 30),   id="(F2, N/A, H2, I2, J2, K2)"),
    pytest.param("hh:mm:sspm", "12:00:00am", (0, 0, 0),     id="(F2, N/A, H2, I2, J2, K2)"),
    pytest.param("hh:mm:sspm", "12:00:00pm", (12, 0, 0),    id="(F2, N/A, H2, I2, J2, K1)"),
    pytest.param("hh:mm:sspm", "01:00:00am", (1, 0, 0),     id="(F2, N/A, H2, I2, J2, K2)"),
    pytest.param("hh:mm:sspm", "11:59:59pm", (23, 59, 59),  id="(F2, N/A, H2, I2, J2, K1)"),

    # [Errors] checks.
    pytest.param("hh:mm:ss", "-1:30:30", None,              id="G1 [Error]"),
    pytest.param("hh:mm:ss", "24:30:30", None,              id="G3 [Error]"),

    pytest.param("hh:mm:sspm", "-1:30:30am", None,          id="H1 [Error]"),
    pytest.param("hh:mm:sspm", "13:30:30am", None,          id="H3 [Error]"),

    pytest.param("hh:mm:ss", "10:-1:30", None,              id="I1 [Error]"),
    pytest.param("hh:mm:ss", "10:60:30", None,              id="I3 [Error]"),

    pytest.param("hh:mm:ss", "10:30:-1", None,              id="J1 [Error]"),
    pytest.param("hh:mm:ss", "10:30:60", None,              id="J3 [Error]"),

    pytest.param("hh:mm:ss", "10-30-30", None,              id="E2 [Error] - wrong separator"),
    pytest.param("hh:mm:sspm", "03:30:30", None,            id="E2 [Error] - missing AM/PM"),
]

@pytest.mark.parametrize("source_string,expected_parts", date_cases)
def test_category_partition_dates(source_string, expected_parts):
    source_format = DateFormat("MM-DD-YYYY")

    if expected_parts is None:
        with pytest.raises(ValueError):
            source_format.parse(source_string)
        return

    year, month, day = expected_parts
    expected_date = datetime.datetime(year, month, day)

    source_parsed = source_format.parse(source_string)

    iso_date = f"{year:04d}-{month:02d}-{day:02d}"
    iso_parsed = DateFormat("YYYY-MM-DD").parse(iso_date)

    assert source_parsed == expected_date
    assert DateFormat("YYYY-MM-DD").format(source_parsed) == iso_date
    assert DateFormat("DD/MM/YYYY").format(iso_parsed) == (
        f"{day:02d}/{month:02d}/{year:04d}")

    if 1970 <= year <= 2069:
        short_year_date = f"{month:02d}-{day:02d}-{year % 100:02d}"
        assert DateFormat("MM-DD-YY").parse(short_year_date) == expected_date


@pytest.mark.parametrize("source_spec,source_string,expected_parts", time_cases)
def test_category_partition_times(source_spec, source_string, expected_parts):
    source_format = DateFormat(source_spec)

    if expected_parts is None:
        with pytest.raises(ValueError):
            source_format.parse(source_string)
        return

    hour, minute, second = expected_parts
    expected_time = datetime.time(hour, minute, second)

    source_parsed = source_format.parse(source_string)

    assert source_parsed.time() == expected_time

    assert DateFormat("hh:mm:ss").format(source_parsed) == \
        f"{hour:02d}:{minute:02d}:{second:02d}"
    assert DateFormat("hh:mm:sspm").format(source_parsed) == \
        f"{hour % 12 or 12:02d}:{minute:02d}:{second:02d}{'am' if hour < 12 else 'pm'}"


"""
Characteristic  |          Blocks
-----------------------------------------------
Day             | L1: Ends in 1, excluding 11
                | L2: Ends in 2, excluding 12
                | L3: Ends in 3, excluding 13
                | L4: All remaining days
-----------------------------------------------
"""
day_cases = [
    pytest.param(21, "21st", id="L1"),
    pytest.param(22, "22nd", id="L2"),
    pytest.param(23, "23rd", id="L3"),
    pytest.param(24, "24th", id="L4"),
]

@pytest.mark.parametrize("day,expected", day_cases)
def test_category_partition_day_suffix(day, expected):
    source_format = DateFormat("DDst")

    date = datetime.datetime(2026, 12, day)
    assert source_format.format(date) == expected

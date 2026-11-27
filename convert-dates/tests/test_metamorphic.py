import pytest
import datetime

from dateformat import DateFormat

date_seeds = [
    pytest.param(2000, 1, 5, id="ordinary-date"),               # Year, Month, Day
    pytest.param(2024, 2, 28, id="leap-year-february"),         # Year, Month, Day
    pytest.param(1973, 2, 27, id="non-leap-year-february"),     # Year, Month, Day
    pytest.param(2005, 6, 29, id="thirty-day-month"),           # Year, Month, Day
    pytest.param(1900, 3, 30, id="thirty-one-day-month"),       # Year, Month, Day
]

time_seeds = [
    pytest.param(9, 58, 1, id="morning"),       # Hour, Minute, Second
    pytest.param(15, 30, 1, id="afternoon"),    # Hour, Minute, Second
    pytest.param(12, 0, 0, id="noon"),          # Hour, Minute, Second
    pytest.param(23, 58, 59, id="late-night"),  # Hour, Minute, Second
]

time_12h_seeds = [
    pytest.param(9, "am", id="morning"),      # Hour, am/pm
    pytest.param(3, "pm", id="afternoon"),    # Hour, am/pm
    pytest.param(12, "am", id="midnight"),    # Hour, am/pm
    pytest.param(12, "pm", id="noon"),        # Hour, am/pm
]

@pytest.mark.parametrize("year,month,day", date_seeds)
def test_increasing_day_preserves_month_and_year(year, month, day):
    date_format = DateFormat("MM/DD/YYYY")
    source = date_format.parse(f"{month:02d}/{day:02d}/{year:04d}")
    transformed = date_format.parse(f"{month:02d}/{day + 1:02d}/{year:04d}")

    assert transformed.year == source.year
    assert transformed.month == source.month
    assert transformed.day == source.day + 1

@pytest.mark.parametrize("year,month,day", date_seeds)
def test_changing_separators_preserves_date(year, month, day):
    source_string = f"{month:02d}/{day:02d}/{year % 100:02d}"
    transformed_string = source_string.replace("/", "-")

    source = DateFormat("MM/DD/YY").parse(source_string)
    transformed = DateFormat("MM-DD-YY").parse(transformed_string)

    assert source == transformed

@pytest.mark.parametrize("year,month,day", date_seeds)
def test_changing_format_preserves_date(year, month, day):
    source = DateFormat("MM-DD-YYYY")
    transformed = DateFormat("YYYY-MM-DD")

    source_string = f"{month:02d}-{day:02d}-{year:04d}"
    source_date = source.parse(source_string)

    transformed_format = transformed.format(source_date)
    transformed_date = transformed.parse(transformed_format)

    assert source_date == transformed_date

@pytest.mark.parametrize("hour,minute,second", time_seeds)
def test_increasing_minute_preserves_hour_and_second(hour, minute, second):
    time_format = DateFormat("hh:mm:ss")
    source = time_format.parse(f"{hour:02d}:{minute:02d}:{second:02d}")
    transformed = time_format.parse(f"{hour:02d}:{minute + 1:02d}:{second:02d}")

    assert transformed.hour == source.hour
    assert transformed.minute == source.minute + 1
    assert transformed.second == source.second

@pytest.mark.parametrize("hour,status", time_12h_seeds)
def test_converting_12h_to_24h_preserves_time(hour, status):
    source = DateFormat("hhpm").parse(f"{hour:02d}{status}")

    converted_hour = hour % 12
    if status == "pm":
        converted_hour = converted_hour + 12

    transformed = DateFormat("hh").parse(f"{converted_hour:02d}")

    assert source.time() == transformed.time()

@pytest.mark.parametrize("year,month,day", date_seeds)
def test_wrong_separator_is_rejected(year, month, day):
    date_format = DateFormat("MM-DD-YYYY")
    source = f"{month:02d}-{day:02d}-{year:04d}"
    transformed = source.replace("-", "/", 1)

    assert date_format.parse(source) == datetime.datetime(year, month, day)

    with pytest.raises(ValueError) as exc:
        date_format.parse(transformed)
    assert str(exc.value) == f"date '{transformed}' does not match format 'MM-DD-YYYY'"

import pytest
import datetime
import calendar
from allpairspy import AllPairs

from dateformat import DateFormat

date_parameters = [
    ["MM/DD/YY", "MM-DD-YY", "MM-DD-YYYY", "YYYY-MM-DD", "YYYY-MMM-DD", "YYYY-MMMMM-DD"], # Source
    ["MM/DD/YY", "MM-DD-YY", "MM-DD-YYYY", "YYYY-MM-DD", "YYYY-MMM-DD", "YYYY-MMMMM-DD"], # Target
    [1900,  1997,   2000,   2025],                                                        # Year                                                       
    [1,     2,      4,      12],                                                          # Month
    [1,     15,     28,     30,     31]                                                   # Day
]


time_parameters = [
    ["hh:mm", "hh:mm:ss", "hhpm"],                        # Source
    ["hh:mm", "hh:mm:ss", "hhpm", "hhPM", "hhPm"],        # Target
    [0,     5,      12,     16,     23],                  # Hour
    [0,     1,     59],                                   # Minute
    [0,     1,     59],                                   # Second
]

def get_date_string(format_str, year, month, day):
    formatted_date = {
      "MM/DD/YY": f"{month:02d}/{day:02d}/{year % 100:02d}",
      "MM-DD-YY": f"{month:02d}-{day:02d}-{year % 100:02d}",
      "MM-DD-YYYY": f"{month:02d}-{day:02d}-{year:04d}",
      "YYYY-MM-DD": f"{year:04d}-{month:02d}-{day:02d}",
      "YYYY-MMM-DD": f"{year:04d}-{calendar.month_abbr[month]}-{day:02d}",
      "YYYY-MMMMM-DD": f"{year:04d}-{calendar.month_name[month]}-{day:02d}",
    }

    return formatted_date[format_str]

def get_time_string(format_str, hour, minute, second):
    formatted_time = {
      "hh:mm": f"{hour:02d}:{minute:02d}",
      "hh:mm:ss": f"{hour:02d}:{minute:02d}:{second:02d}",
      "hhpm": f"{hour % 12 or 12:02d}{'am' if hour < 12 else 'pm'}",
      "hhPM": f"{hour % 12 or 12:02d}{'AM' if hour < 12 else 'PM'}",
      "hhPm": f"{hour % 12 or 12:02d}{'Am' if hour < 12 else 'Pm'}"
    }

    return formatted_time[format_str]

date_pairwise_cases = list(AllPairs(date_parameters))
time_pairwise_cases = list(AllPairs(time_parameters))

@pytest.mark.parametrize("source,target,year,month,day", date_pairwise_cases)
def test_pairwise_convert_dates(source, target, year, month, day):
    source_format = DateFormat(source)
    source_string = get_date_string(source, year, month, day)

    try:
        date = datetime.datetime(year, month, day)
    except ValueError:
        if (month == 2 and (day > 28)) or\
           (month == 4 and (day > 30)):
            with pytest.raises(ValueError) as exc_info:
                source_format.parse(source_string)
            assert str(exc_info.value) == "day is out of range for month"
            return

    if year < 1970 and ("YYYY" not in source or "YYYY" not in target):
        pytest.skip("Two-digit years support years 1970-2069")
    
    target_format = DateFormat(target)
    target_string = get_date_string(target, year, month, day)

    assert source_format.parse(source_string) == date
    assert source_format.parse(source_string) == target_format.parse(target_string)

    invalid_string = f"{source_string}!"
    with pytest.raises(ValueError) as exc:
        source_format.parse(invalid_string)
    assert str(exc.value) == f"date '{invalid_string}' does not match format '{source}'"
    return

@pytest.mark.parametrize("source,target,hour,minute,second", time_pairwise_cases)
def test_pairwise_convert_times(source, target, hour, minute, second):
    source_format = DateFormat(source)
    source_string = get_time_string(source, hour, minute, second)

    expected_minute = minute if "mm" in source else 0
    expected_second = second if "ss" in source else 0

    target_format = DateFormat(target)
    target_string = get_time_string(target, hour, expected_minute, expected_second)

    time = datetime.time(hour, expected_minute, expected_second)

    assert source_format.parse(source_string).time() == time
    assert target_format.format(source_format.parse(source_string)) == target_string

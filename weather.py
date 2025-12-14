import csv
from datetime import datetime
DEGREE_SYMBOL = u"\N{DEGREE SIGN}C"

def format_temperature(temp):
    return f"{temp}{DEGREE_SYMBOL}"


def convert_f_to_c(temp_in_fahrenheit):
    return round((temp_in_fahrenheit - 32) * 5 / 9, 1)


def convert_date(iso_string):
    dt = datetime.fromisoformat(iso_string)
    return dt.strftime("%A %d %B %Y")

# # 1 Question (PASS - NO TEST)
def format_temperature(temp):
    """Takes a temperature and returns it in string format with the degrees
        and Celcius symbols.

    Args:
        temp: A string representing a temperature.
    Returns:
        A string contain the temperature and "degrees Celcius."
    """
    return f"{temp}{DEGREE_SYMBOL}"

temperature = 25
print(format_temperature(temperature))

# #2 Question (PASS TEST)
def convert_date(iso_string):
    """Converts and ISO formatted date into a human-readable format.

    Args:
        iso_string: An ISO date string.
    Returns:
        A date formatted like: Weekday Date Month Year e.g. Tuesday 06 July 2021
    """
    date = datetime.fromisoformat(iso_string)
    return date.strftime("%A %d %B %Y")

print(convert_date("2021-07-06"))

#3 Question (PASS TEST)
def convert_f_to_c(temp_in_fahrenheit):
    """Converts a temperature from Fahrenheit to Celcius.

    Args:
        temp_in_fahrenheit: float representing a temperature.
    Returns:
        A float representing a temperature in degrees Celcius, rounded to 1 decimal place.
    """
    celsius = (float(temp_in_fahrenheit) - 32) * 5/9
    print(type(temp_in_fahrenheit))
    return round(celsius, 1)
    

print(convert_f_to_c(64.4))

# 4 Question (PASS TEST)
def calculate_mean(weather_data):
    """Calculates the mean value from a list of numbers.

    Args:
        weather_data: a list of numbers (ints, floats, or numeric strings).
    Returns:
        An int or float representing the mean value.
    """
    total = 0
    count = len(weather_data)

    for value in weather_data:
        total += float(value)

    mean = total / count

    # Return int if mean is a whole number
    if mean.is_integer():
        return int(mean)

    return mean

# # #5 Question (PASS TEST)
def load_data_from_csv(csv_file):
    """Reads a csv file and stores the data in a list.

    Args:
        csv_file: a string representing the file path to a csv file.
    Returns:
        A list of lists, where each sublist is a (non-empty) line in the csv file.
    """
    data = []

    with open(csv_file, newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header row

        for row in reader:
            if row:
                # Convert numeric values to int
                data.append([
                    row[0],
                    int(row[1]),
                    int(row[2])
                ])
    return data

# ---- Print data to screen ----
data = load_data_from_csv("/Users/tesstrenear/Documents/SheCodes/Python/tess-weather-project/tests/data/example_one.csv")

for row in data:
    print(row)

# # #6 Question (PASS TEST)

def find_min(weather_data):
    """Calculates the minimum value in a list of numbers.

    Args:
        weather_data: A list of numbers.
    Returns:
        The minimum value and its position in the list.
        (In case of multiple matches, return the index of the last example.)
    """
    if not weather_data:
        return ()

    min_value = float(weather_data[0])
    min_index = 0

    for index, value in enumerate(weather_data):
        value = float(value)

        # Use <= to ensure the *last* occurrence is captured
        if value <= min_value:
            min_value = value
            min_index = index

    return (min_value, min_index)


# --- Example usage ---
temperatures = [49, 57, 56, 55, 53, 49]
result = find_min(temperatures)

# Print the result
print("Minimum value and its last index:", result)

#7 Question (PASS TEST)
def find_max(weather_data):
    """Calculates the maximum value in a list of numbers.

    Args:
        weather_data: A list of numbers (int, float, or numeric strings).
    Returns:
        The maximum value and its position in the list.
        (In case of multiple matches, return the index of the last example.)
        Returns () if the list is empty.
    """
    if not weather_data:
        return ()

    max_val = float(weather_data[0])
    max_idx = 0

    for i, val in enumerate(weather_data):
        val = float(val)
        # Use >= to get the last occurrence of duplicates
        if val >= max_val:
            max_val = val
            max_idx = i

    return (max_val, max_idx)


# --- Example usage ---
if __name__ == "__main__":
    data = [4, 9, 2, 9, 5]
    maximum, index = find_max(data)

    print("Maximum value:", maximum)          # Output: 9.0
    print("Index of last occurrence:", index) # Output: 3

    # Another example with strings
    temperatures = ["49", "57", "56", "55", "53", "49"]
    max_temp, max_idx = find_max(temperatures)
    print("Maximum temperature:", max_temp)    # Output: 57.0
    print("Last index of max temperature:", max_idx)  # Output: 1

# #8 Question (PASS TEST)
def generate_summary(weather_data):
    """Outputs a summary for the given weather data.

    Args:
        weather_data: A list of lists, where each sublist represents a day of weather data.
    Returns:
        A string containing the summary information.
    """
    if not weather_data:
        return ""

    num_days = len(weather_data)
    
    # Find overall min and max temperatures and their dates
    min_temp_f = float('inf')
    max_temp_f = float('-inf')
    min_temp_date = ""
    max_temp_date = ""
    
    total_min = 0
    total_max = 0
    
    for iso_string, min_f, max_f in weather_data:
        total_min += min_f
        total_max += max_f
        
        if min_f < min_temp_f:
            min_temp_f = min_f
            min_temp_date = iso_string
        
        if max_f > max_temp_f:
            max_temp_f = max_f
            max_temp_date = iso_string
    
    # Convert to Celsius
    min_temp_c = convert_f_to_c(min_temp_f)
    max_temp_c = convert_f_to_c(max_temp_f)
    avg_low_c = convert_f_to_c(total_min / num_days)
    avg_high_c = convert_f_to_c(total_max / num_days)
    
    # Format dates
    min_date_str = convert_date(min_temp_date)
    max_date_str = convert_date(max_temp_date)
    
    lines = [
        f"{num_days} Day Overview",
        f"  The lowest temperature will be {format_temperature(min_temp_c)}, and will occur on {min_date_str}.",
        f"  The highest temperature will be {format_temperature(max_temp_c)}, and will occur on {max_date_str}.",
        f"  The average low this week is {format_temperature(avg_low_c)}.",
        f"  The average high this week is {format_temperature(avg_high_c)}."
    ]
    
    return "\n".join(lines) + "\n"
  

# #9 Question (PASS TEST)
def generate_daily_summary(weather_data):
    """Return a single string exactly matching example_*_daily_summary.txt."""
    if not weather_data:
        return ""

    lines = []

    for index, (iso_string, min_f, max_f) in enumerate(weather_data):
        date_str = convert_date(iso_string)
        min_c = convert_f_to_c(min_f)
        max_c = convert_f_to_c(max_f)

        lines.append(f"---- {date_str} ----")
        lines.append(f"  Minimum Temperature: {format_temperature(min_c)}")
        lines.append(f"  Maximum Temperature: {format_temperature(max_c)}")
        lines.append("")  # Always add blank line after each day

    return "\n".join(lines) + "\n"




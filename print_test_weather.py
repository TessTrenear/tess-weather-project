# # # Function 1: format_temperature (DONE)

# # DEGREE_SYMBOL = u"\N{DEGREE SIGN}C"

# # def format_temperature(temp):
# #     return f"{temp}{DEGREE_SYMBOL}"

# # temperature = 25
# # print(format_temperature(temperature))

# # # Function 2: convert_date (WORK IN PROGRESS) ****

# # from weather import convert_date

# # def convert_date(iso_string):
# #     date = convert_date.fromisoformat(iso_string)
# #     return date.strftime("%A %d %B %Y")

# #     convert_date("2021-07-06")

# # # Function 3: convert_f_to_c (DONE)

# # from weather import convert_f_to_c

# # def convert_f_to_c(temp_in_fahrenheit):
# #     celsius = (temp_in_fahrenheit - 32) * 5/9
# #     return round(celsius, 1)

# # print(convert_f_to_c(77)) # Output: 25.0

# # # Function 4: calculate_mean (DONE)

# # from weather import calculate_mean

# # def calculate_mean(weather_data):
# #     total = sum(weather_data)      # add all the numbers together
# #     count = len(weather_data)      # count how many numbers there are
# #     return total / count            # divide total by count to get the mean

# # print(calculate_mean([10, 20, 30]))  # Output: 20.0

# #Function 5: load_data_from_csv (IN PROGRESS) ****

# # from weather import load_data_from_csv 

# # def load_data_from_csv(csv_file):
# #     data = []
# #     with open(csv_file, newline='') as f:
# #         reader = csv.reader(f)
# #         for row in reader:
# #             if row:  # skip empty lines
# #                 data.append(row)
# #     return data

# # file_path = '/Users/tesstrenear/Documents/SheCodes/Python/tess-weather-project/tests/data/example_one.csv'
# # weather_data = load_data_from_csv(file_path)
# # print(weather_data)


# # Function 6: find_min (DONE)

# from weather import find_min

# def find_min(weather_data):
#     if not weather_data:
#         return None, None

#     min_val = weather_data[0]
#     min_idx = 0

#     for i, val in enumerate(weather_data):
#         if val <= min_val:   # <= ensures we get last occurrence if there are duplicates
#             min_val = val
#             min_idx = i

#     return min_val, min_idx

# if __name__ == "__main__": # Example usage:
#     data = [7, 3, 5, 3, 9, 3]
#     minimum, index = find_min(data)
#     print("Minimum value:", minimum)  # should print 3
#     print("Index of last occurrence of minimum:", index)  # should print 5

# # Function 7: find_max

# def find_max(weather_data):

#     if not weather_data:
#         return None, None

#     max_val = weather_data[0]
#     max_idx = 0

#     for i, val in enumerate(weather_data):
#         if val >= max_val:  # >= ensures that if there are duplicates, we get the last one
#             max_val = val
#             max_idx = i

#     return max_val, max_idx

# # Example usage:
# if __name__ == "__main__":
#     data = [4, 9, 2, 9, 5]
#     maximum, index = find_max(data)
#     print("Maximum value:", maximum)          # should print 9
#     print("Index of last occurrence:", index) # should print 3


# # Function 8: generate_summary

# def generate_summary(weather_data):
#     """Outputs a summary for the given weather data.

#     Args:
#         weather_data: A list of lists, where each sublist represents a day of weather data.
#     Returns:
#         A string containing the summary information.
#     """

#     pass

# Function 9: generate_daily_summary

def generate_daily_summary(weather_data):
    """Outputs a daily summary for the given weather data.

    Args:
        weather_data: A list of lists, where each sublist represents a day of weather data.
    Returns:
        A string containing the summary information.
    """
    pass



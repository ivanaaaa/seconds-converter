# main.py

# Ask user for input
total_seconds = int(input("Enter number of seconds: "))

# Define time units
SECONDS_IN_YEAR = 365 * 24 * 60 * 60
SECONDS_IN_MONTH = 30 * 24 * 60 * 60
SECONDS_IN_DAY = 24 * 60 * 60
SECONDS_IN_HOUR = 60 * 60

# Calculate years
years = total_seconds // SECONDS_IN_YEAR
remaining_seconds = total_seconds % SECONDS_IN_YEAR

# Calculate months
months = remaining_seconds // SECONDS_IN_MONTH
remaining_seconds = remaining_seconds % SECONDS_IN_MONTH

# Calculate days
days = remaining_seconds // SECONDS_IN_DAY
remaining_seconds = remaining_seconds % SECONDS_IN_DAY

# Calculate hours
hours = remaining_seconds // SECONDS_IN_HOUR
remaining_seconds = remaining_seconds % SECONDS_IN_HOUR

# Output the result
print(
    f"{total_seconds} seconds is approximately: "
    f"{years} years, {months} months, {days} days, "
    f"{hours} hours, and {remaining_seconds} seconds."
)

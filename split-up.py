import csv

def split_csv(filename, lines_per_file=4):
    """
    Split a CSV file into multiple parts with the same header.
    Each split file will contain 'lines_per_file' lines from the body of the CSV.
    """
    with open(filename, 'r', newline='') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)  # Extract the header

        file_count = 1
        current_lines = []

        for row in reader:
            current_lines.append(row)
            if len(current_lines) == lines_per_file:
                write_to_file(f'{filename}_part{file_count}.csv', header, current_lines)
                current_lines = []
                file_count += 1

        # Write any remaining lines to a file
        if current_lines:
            write_to_file(f'{filename}_part{file_count}.csv', header, current_lines)

def write_to_file(filename, header, rows):
    """
    Write header and rows to a CSV file.
    """
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(header)
        writer.writerows(rows)
        print(f'Written {len(rows)} lines to {filename}')

# Usage
split_csv('upOctober272025csv.csv')  # Replace
# 'your_file.csv' with
# your CSV file name


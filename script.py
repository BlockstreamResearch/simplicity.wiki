import re

# Function to remove all instances of the pattern from a string
def remove_pattern(input_string):
    return re.sub(r'b-\d+-\d+-\d+-', '', input_string)

# Input file path (change this to your input file)
input_file_path = 'Supported-Jets.md'

# Output file path (change this to your desired output file)
output_file_path = 'Supported-Jets-2.md'

# Read the input file
with open(input_file_path, 'r') as infile:
    file_contents = infile.read()

# Remove all instances of the pattern from the file contents
new_contents = remove_pattern(file_contents)

# Write the modified contents to the output file
with open(output_file_path, 'w') as outfile:
    outfile.write(new_contents)

print(f'Pattern removed from {input_file_path} and saved to {output_file_path}')

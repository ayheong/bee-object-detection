import os

def update_first_value_in_txt_files(directory):
    # Create a new directory with "_1" appended to the original directory name
    updated_directory = directory + '_1'
    os.makedirs(updated_directory, exist_ok=True)

    # Iterate through all files in the directory
    for file_name in os.listdir(directory):
        file_path = os.path.join(directory, file_name)

        # Only process .txt files
        if os.path.isfile(file_path) and file_name.endswith('.txt'):
            updated_lines = []
            
            # Read and modify each line
            with open(file_path, 'r') as file:
                for line in file:
                    parts = line.split()
                    if parts:  # Ensure the line is not empty
                        parts[0] = '1'  # Update the first value
                        updated_lines.append(' '.join(parts) + '\n')

            # Write the updated lines to a new file in the updated directory
            new_file_path = os.path.join(updated_directory, file_name)
            with open(new_file_path, 'w') as file:
                file.writelines(updated_lines)

            print(f"Updated file saved to: {new_file_path}")

directory_path = 'data_split_fixed/labels/test'
update_first_value_in_txt_files(directory_path)
directory_path = 'data_split_fixed/labels/val'
update_first_value_in_txt_files(directory_path)
directory_path = 'data_split_fixed/labels/train'
update_first_value_in_txt_files(directory_path)

print("Updates completed successfully.")


import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    potential_path = os.path.join(working_directory, file_path)

    abs_working_directory = os.path.abspath(working_directory)
    abs_potential_path = os.path.abspath(potential_path)

    if not abs_potential_path.startswith(abs_working_directory):
        return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

    if os.path.isfile(abs_potential_path) == False:
        return (f'Error: File not found or is not a regular file: "{file_path}"')

    try:
        with open(abs_potential_path, "r") as f:
            content = f.read(MAX_CHARS + 1)
            if len(content) <= MAX_CHARS:
                return content
            else:
                return content[:MAX_CHARS] + f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except Exception as e:
        return (f"Error: {e}")
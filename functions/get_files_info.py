import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    potential_path = os.path.join(working_directory, directory)

    abs_working_directory = os.path.abspath(working_directory)
    abs_potential_path = os.path.abspath(potential_path)

    if not abs_potential_path.startswith(abs_working_directory):
        return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

    if os.path.isdir(abs_potential_path) == False:
        return (f'Error: "{directory}" is not a directory')

    try:
        item_names = os.listdir(abs_potential_path)

        file_info_list = []

        for item_name in item_names:
            full_item_path = os.path.join(abs_potential_path, item_name)
            
            is_dir = os.path.isdir(full_item_path)
            file_size = os.path.getsize(full_item_path)

            file_info_list.append(f"- {item_name}: file_size={file_size} bytes, is_dir={is_dir}")

        final_output_string = "\n".join(file_info_list)
        return final_output_string
        
    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory to list, relative to the working directory. Defaults to '.'.",
            ),
        },
    ),
)

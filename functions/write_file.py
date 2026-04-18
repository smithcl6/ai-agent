import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            raise Exception(f'Cannot list "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(target_file):
            raise Exception(f'Cannot write to "{file_path}" as it is a directory')
        os.makedirs(file_path, exist_ok=True)
        file = open(target_file, mode="w")
        file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites an existing file or creates a new file with given content.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The target file that is written to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that is written into the target file."
            )
        },
        required=["file_path", "content"]
    )

)
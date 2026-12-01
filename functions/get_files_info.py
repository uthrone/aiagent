import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs=os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
  
    
        common_target_dir = os.path.commonpath([working_dir_abs, target_dir])
        if not common_target_dir== working_dir_abs:
            

            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
   


        line=[]
        for name in os.listdir(target_dir):
            full=os.path.join(target_dir,name)
            size = os.path.getsize(full)
            flag = os.path.isdir(full)
            entry = f"- {name}: file_size={size} bytes, is_dir={flag}"
            line.append(entry)
        return "\n".join(line)
    except Exception as e:
        return f"Error: {e}" 
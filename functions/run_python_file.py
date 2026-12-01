import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of command-line arguments to pass to the script",
}
            },
        "required": ["file_path"],    
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs=os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
  
    
        common_target_dir = os.path.commonpath([working_dir_abs, target_dir])
        if not common_target_dir== working_dir_abs:
            

            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_dir]
        if args is not None:
            command.extend(args)
        outcome = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30,)

        collect=[]
        if outcome.returncode !=0:
            collect.append(f"Process exited with code {outcome.returncode}")
        if not outcome.stdout and not outcome.stderr:
            collect.append("No output produced")
        else:
            if outcome.stdout:
                collect.append(f"STDOUT:\n{outcome.stdout}")
            if outcome.stderr:
                collect.append(f"STDERR:\n{outcome.stderr}")
        


        return "\n".join(collect)
        

        

        




        
        
    except Exception as e:
        return f"Error: executing Python file: {e}"

            
        
        
        
   
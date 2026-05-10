import os

files_to_include = [
    "backend/app/main.py",
    "backend/app/api/endpoints.py",
    "backend/app/models/schemas.py",
    "backend/app/core/decision_engine.py",
    "backend/app/core/factorization.py",
    "backend/app/core/fuzzy_engine.py",
    "backend/app/core/gpu_engine.py",
    "backend/app/core/ml_engine.py",
    "backend/app/core/probabilistic_engine.py",
    "backend/app/core/xai_engine.py",
    "backend/simulate_stream.py",
    "backend/test_benchmark.py",
    "backend/run.py",
    "frontend/src/App.jsx",
    "frontend/src/index.css",
    "frontend/src/main.jsx",
    "frontend/src/App.css",
]

output_file = "c:/Users/Innocent/Documents/finalde/Full_Source_Code.md"

with open(output_file, 'w', encoding='utf-8') as outfile:
    outfile.write("# Full Source Code\n\n")
    for filepath in files_to_include:
        full_path = os.path.join("c:/Users/Innocent/Documents/finalde", filepath)
        if os.path.exists(full_path):
            ext = filepath.split('.')[-1]
            lang = ext
            if ext == 'py':
                lang = 'python'
            elif ext in ['jsx', 'js']:
                lang = 'javascript'
            elif ext == 'css':
                lang = 'css'
            
            outfile.write(f"## `{filepath}`\n\n")
            outfile.write(f"```{lang}\n")
            try:
                with open(full_path, 'r', encoding='utf-8') as infile:
                    outfile.write(infile.read())
            except Exception as e:
                outfile.write(f"// Error reading file: {e}\n")
            outfile.write(f"\n```\n\n")

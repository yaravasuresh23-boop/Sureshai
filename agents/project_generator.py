import os

class ProjectGenerator:

    def can_handle(self, text):
        text = text.lower()
        return "create python project" in text

    def execute(self, text):
        project_name = text.split("called")[-1].strip()

        base_path = os.path.join(os.getcwd(), project_name)

        os.makedirs(os.path.join(base_path, project_name), exist_ok=True)

        files = {
            os.path.join(base_path, "main.py"): f"""from {project_name}.core import run

def main():
    print("Starting {project_name}")
    run()

if __name__ == "__main__":
    main()
""",

            os.path.join(base_path, project_name, "core.py"): """def run():
    print("Core running")
""",

            os.path.join(base_path, "README.md"): f"# {project_name}\n",
            os.path.join(base_path, "requirements.txt"): ""
        }

        for path, content in files.items():
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

        return f"Project '{project_name}' created successfully."
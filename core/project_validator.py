import os

BUILTIN_PACKAGES = {
    "os",
    "sys",
    "json",
    "pickle",
    "re",
    "time",
    "math",
    "threading",
    "subprocess",
    "pathlib",
    "typing",
    "random"
}


def fix_requirements(project_path):
    req = os.path.join(project_path, "requirements.txt")

    if not os.path.exists(req):
        return

    with open(req, "r", encoding="utf-8") as f:
        packages = [line.strip() for line in f if line.strip()]

    fixed = []

    for package in packages:
        name = package.lower()

        if name in BUILTIN_PACKAGES:
            continue

        if name == "keras":
            fixed.append("tensorflow")
            continue

        fixed.append(package)

    fixed = sorted(set(fixed))

    with open(req, "w", encoding="utf-8") as f:
        f.write("\n".join(fixed))


def validate_project(project_path):
    fix_requirements(project_path)
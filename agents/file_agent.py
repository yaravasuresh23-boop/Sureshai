import os
import re


class FileAgent:

    def can_handle(self, text):
        text = text.lower()

        commands = [
            "create file",
            "make file",
            "read file",
            "open file",
            "list files",
            "current directory",
            "delete file",
            "create folder",
            "make folder"
        ]

        return any(cmd in text for cmd in commands)

    # -------------------------
    # MAIN HANDLER (IMPORTANT)
    # -------------------------
    def handle(self, text):
        text = text.lower().strip()

        results = []

        # -------------------------
        # CREATE FILE
        # -------------------------
        if "create file" in text or "make file" in text:
            filename = self.extract_filename(text) or "notes.txt"

            with open(filename, "w", encoding="utf-8") as f:
                f.write("")

            results.append(f"Created file: {filename}")

        # -------------------------
        # READ FILE
        # -------------------------
        if "read file" in text or "open file" in text:
            filename = self.extract_filename(text)

            if filename and os.path.exists(filename):
                with open(filename, "r", encoding="utf-8") as f:
                    content = f.read()

                results.append(content if content else "File is empty.")
            else:
                results.append("File not found.")

        # -------------------------
        # LIST FILES
        # -------------------------
        if "list files" in text or "current directory" in text:
            files = os.listdir(".")
            results.append("\n".join(files))

        # -------------------------
        # DELETE FILE
        # -------------------------
        if "delete file" in text:
            filename = self.extract_filename(text)

            if filename and os.path.exists(filename):
                os.remove(filename)
                results.append(f"Deleted file: {filename}")
            else:
                results.append("File not found.")

        # -------------------------
        # CREATE FOLDER
        # -------------------------
        if "create folder" in text or "make folder" in text:
            folder = self.extract_folder(text) or "NewFolder"

            os.makedirs(folder, exist_ok=True)
            results.append(f"Folder created: {folder}")

        return "[FileAgent] " + " | ".join(results) if results else None

    # -------------------------
    # HELPERS
    # -------------------------
    def extract_filename(self, text):
        # finds words like notes.txt, file.txt, etc.
        match = re.findall(r"\b[\w\-]+\.\w+\b", text)
        return match[0] if match else None

    def extract_folder(self, text):
        words = text.split()
        ignore = ["create", "make", "folder", "new", "a"]

        for w in words:
            if w not in ignore:
                return w

        return None
def split_tasks(text):

    separators = [" and ", ","]

    tasks = [text]

    for sep in separators:
        new_tasks = []

        for task in tasks:
            new_tasks.extend(task.split(sep))

        tasks = new_tasks

    return [task.strip() for task in tasks if task.strip()]
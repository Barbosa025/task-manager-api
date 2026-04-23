tasks = []
current_id = 1

def create_task(title):
    global current_id

    task = {
        "id": current_id,
        "title": title,
        "done": False
    }

    tasks.append(task)
    current_id += 1
    return task


def get_tasks():
    return tasks


def get_task(task_id):
    return next((t for t in tasks if t["id"] == task_id), None)


def update_task(task_id, title=None, done=None):
    task = get_task(task_id)

    if not task:
        return None

    if title is not None:
        task["title"] = title

    if done is not None:
        task["done"] = done

    return task


def delete_task(task_id):
    global tasks
    task = get_task(task_id)

    if not task:
        return False

    tasks = [t for t in tasks if t["id"] != task_id]
    return True
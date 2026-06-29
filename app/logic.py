def addTask(filepath, task):
    if (
        type(task) != str
        or task.isspace()
        or task.isdecimal()
        or task.isdigit()
        or task == ""
    ):
        raise ValueError
    with open(filepath, "r+") as f:
        for line in f.readlines():
            if line.split(",")[0] == task:
                raise KeyError
        f.write(f"{task},Incomplete\n")


def markComplete(filepath, task):
    if (
        type(task) != str
        or task.isspace()
        or task.isdecimal()
        or task.isdigit()
        or task == ""
    ):
        raise ValueError
    emp = []
    isAdded = 0
    with open(filepath, "r+") as f:
        file_content = f.readlines()
        f.seek(0)
        if f.read() == "":
            raise EOFError
        for line in file_content:
            if line.split(",")[0] == task and line.split(",")[1] == "Incomplete\n":
                emp.append(f"{task},Complete\n")
                isAdded = 1
            elif line.split(",")[0] == task and line.split(",")[1] == "Complete\n":
                raise NameError
            else:
                emp.append(line)
        if isAdded == 0:
            raise KeyError
        f.seek(0)
        f.writelines(emp)
        f.truncate()


def deleteTask(filepath, task):
    if (
        type(task) != str
        or task.isspace()
        or task.isdecimal()
        or task.isdigit()
        or task == ""
    ):
        raise ValueError

    isPerformed = 0
    emp = []
    with open(filepath, "r+") as f:
        for line in f.readlines():
            if line.split(",")[0] != task:
                emp.append(line)
            else:
                isPerformed = 1
        if isPerformed == 0:
            raise KeyError
        f.seek(0)
        f.writelines(emp)
        f.truncate()


def viewTask(filepath):
    with open(filepath, "r") as f:
        print(f.read())

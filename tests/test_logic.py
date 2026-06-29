import pytest
import app.logic as logic


@pytest.fixture
def sample_file(tmp_path):
    return tmp_path / "test.txt"


@pytest.mark.parametrize(
    "file_content, task,result",
    [
        ("bath,Incomplete\n", "eat", "bath,Incomplete\neat,Incomplete\n"),
        ("bath,Complete\n", "eat", "bath,Complete\neat,Incomplete\n"),
        ("", "eat", "eat,Incomplete\n"),
    ],
)
def test_addTask(sample_file, file_content, task, result):
    sample_file.write_text(file_content)
    logic.addTask(sample_file, task)
    data = sample_file.read_text()
    assert data == result


def test_addTaskError(sample_file):
    sample_file.write_text("bath,Incomplete\n")
    with pytest.raises(KeyError):
        logic.addTask(sample_file, "bath")
    
    sample_file.write_text("")
    with pytest.raises(ValueError):
        logic.addTask(sample_file, 1234)
    with pytest.raises(ValueError):
        logic.addTask(sample_file, "1234")
    with pytest.raises(ValueError):
        logic.addTask(sample_file, "")
    with pytest.raises(ValueError):
        logic.addTask(sample_file, "    ")

def test_markComplete(sample_file):
    sample_file.write_text("bath,Incomplete\n")
    logic.markComplete(sample_file,"bath")
    data = sample_file.read_text()
    assert data == "bath,Complete\n"

@pytest.mark.parametrize("file_content,task",[("bath,Complete\n", "bath"),("eat,Complete\n","eat")])
def test_markCompleteNameError(sample_file,file_content,task):
    sample_file.write_text(file_content)
    with pytest.raises(NameError):
        logic.markComplete(sample_file,task)
        
        
def test_markCompleteKeyError(sample_file):
    sample_file.write_text("bath,Incomplete\n")
    with pytest.raises(KeyError):
        logic.markComplete(sample_file,"eat")

def test_markCompleteEmptyError(sample_file):
    sample_file.write_text("")
    with pytest.raises(EOFError):
        logic.markComplete(sample_file,"bath")

@pytest.mark.parametrize("file_content, task, result",[("bath,Incomplete\n","bath",""),("bath,Complete\n","bath","")])
def test_deleteTask(sample_file,file_content,task,result):
    sample_file.write_text(file_content)
    logic.deleteTask(sample_file,task)
    data = sample_file.read_text()
    assert data == result
    
def test_deleteTaskValueError(sample_file):
    sample_file.write_text("")
    with pytest.raises(ValueError):
        logic.deleteTask(sample_file, 1234)
    with pytest.raises(ValueError):
        logic.deleteTask(sample_file, "1234")
    with pytest.raises(ValueError):
        logic.deleteTask(sample_file, "")
    with pytest.raises(ValueError):
        logic.deleteTask(sample_file, "    ")

def test_deleteTaskKeyError(sample_file):
    sample_file.write_text("Bath,Incomplete\n")
    with pytest.raises(KeyError):
        logic.deleteTask(sample_file,"eat")
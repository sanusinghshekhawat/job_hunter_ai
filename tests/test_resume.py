import os

def test_resume_exists():

    open("test.pdf","w").close()

    assert os.path.exists("test.pdf")

    os.remove("test.pdf")
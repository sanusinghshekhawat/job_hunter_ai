from src.engine import save_results
from src.paths import CSV_FILE

def test_csv():

    jobs=[{

    "title":"Data Analyst",

    "company":"Test",

    "location":"Remote",

    "url":"test",

    "source":"Indeed"

    }]

    save_results(jobs)

    assert CSV_FILE.exists()

    CSV_FILE.unlink()
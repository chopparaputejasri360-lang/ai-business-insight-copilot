from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from insight_engine import analyse_csv
def test_sample_data():
    result=analyse_csv(ROOT/"data"/"sample_sales.csv")
    assert result["rows"]==3000
    assert "revenue" in result["numeric_totals"]

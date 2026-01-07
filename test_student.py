from app.main import get_student_details

def test_student_details():
    result = get_student_details()
    assert result["name"] == "nandan"
    assert result["marks"] == 85
    assert result["age"] == 21

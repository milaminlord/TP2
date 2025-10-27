import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from module1 import Module


def test_module_average():
    m1 = Module(
        "MTI",
        "Methods & Technologies of Implementation",
        coef=3,
        credit=5,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )

    m1.set_grade(tp=10, exam=12)
    print("Module average:", m1.name, "=", m1.calculate_average())
    average = m1.calculate_average()
    assert round(average, 2) == round((10 * 0.4 + 12 * 0.6), 2)


if __name__ == "__main__":
    print(test_module_average())

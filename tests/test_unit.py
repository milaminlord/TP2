import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from module1 import Module
from unit import Unit


def test_unit_average_and_credits():

    m1 = Module(
        "MTI",
        "Methods & Technologies of Implementation",
        coef=3,
        credit=5,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    m2 = Module(
        "AABD",
        "Database architecture and administration",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )

    u11 = Unit("UEM11", "UE Méthodologie", [m1, m2])

    m1.set_grade(tp=10, exam=12)
    m2.set_grade(tp=8, exam=6)

    avg1 = m1.calculate_average()
    avg2 = m2.calculate_average()
    unit_avg = u11.calculate_average()
    unit_credits = u11.calculate_credits()

    print("Module average:", m1.name, "=", avg1)
    print("Module average:", m2.name, "=", avg2)
    print("Unit average:", unit_avg)
    print("Unit credits:", unit_credits)

    assert round(avg1, 1) == round(10 * 0.4 + 12 * 0.6, 1)
    assert round(avg2, 1) == round(8 * 0.4 + 6 * 0.6, 1)
    assert isinstance(unit_avg, (float, int))
    assert unit_credits <= m1.credit + m2.credit


if __name__ == "__main__":
    print(test_unit_average_and_credits())

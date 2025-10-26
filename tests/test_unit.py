import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from module1 import Module
from unit import Unit


if __name__ == "__main__":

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

    print("Module average:", m1.name, "=", m1.calculate_average())
    print("Module average:", m2.name, "=", m2.calculate_average())
    print("Unit average:", u11.calculate_average())
    print("Unit credits:", u11.calculate_credits())

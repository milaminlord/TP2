import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from module1 import Module
from unit import Unit
from Semester import Semester


def test_semester_average():
    m1 = Module(
        "F111",
        "Réseaux des couches basses",
        coef=3,
        credit=6,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    m2 = Module(
        "F112",
        "Algorithmique Avancée et Complexité",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )

    uef11 = Unit("UEF11", "UE Fondamentale 1", [m1, m2])
    m1.set_grade(tp=12, exam=14)
    m2.set_grade(tp=10, exam=11)

    sem1 = Semester("S1", "Premier Semestre", [uef11])

    avg = sem1.calculate_average()
    sem1.display_info()
    assert isinstance(avg, (int, float))
    assert 0 <= avg <= 20


if __name__ == "__main__":
    print(test_semester_average())

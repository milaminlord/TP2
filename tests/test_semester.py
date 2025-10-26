import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from module1 import Module
from unit import Unit
from Semester import Semester


if __name__ == "__main__":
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

    m3 = Module(
        "F121",
        "Système d’exploitation",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    m4 = Module(
        "F122",
        "Architectures Modernes des Systèmes Informatiques",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    uef12 = Unit("UEF12", "UE Fondamentale 2", [m3, m4])

    m5 = Module(
        "M111",
        "Architecture et administration des bases de données",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    m6 = Module(
        "M112",
        "Méthodes et Technologies d’Implémentation",
        coef=3,
        credit=5,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    uem11 = Unit("UEM11", "UE Méthodologie", [m5, m6])

    m7 = Module(
        "D111",
        "Systèmes de Communication Vocaux et Vidéos",
        coef=2,
        credit=2,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    ued11 = Unit("UED11", "UE Découverte", [m7])

    m8 = Module(
        "T111",
        "Cloud Computing",
        coef=1,
        credit=1,
        hours_tp=1,
        continous_percent=100,
        exam_percent=0,
    )
    uet11 = Unit("UET11", "UE Transversale", [m8])

    m1.set_grade(tp=12, exam=14)
    m2.set_grade(tp=10, exam=11)
    m3.set_grade(tp=9, exam=12)
    m4.set_grade(tp=8, exam=10)
    m5.set_grade(tp=11, exam=13)
    m6.set_grade(tp=10, exam=15)
    m7.set_grade(tp=9, exam=11)
    m8.set_grade(tp=14, exam=0)

    sem1 = Semester("S1", "Premier Semestre", [uef11, uef12, uem11, ued11, uet11])

    sem1.display_info()

from module1 import Module
from unit import Unit
from Semester import Semester

if __name__ == "__main__":
    #                      SEMESTRE 1
    # --- UEF11 ---
    f111 = Module(
        "F111",
        "Réseaux des couches basses",
        coef=3,
        credit=6,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    f112 = Module(
        "F112",
        "Algorithmique Avancée et Complexité",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    uef11 = Unit("UEF11", "UE Fondamentales 1", [f111, f112])

    # --- UEF12 ---
    f121 = Module(
        "F121",
        "Système d’exploitation",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    f122 = Module(
        "F122",
        "Architectures Modernes des Systèmes Informatiques",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    uef12 = Unit("UEF12", "UE Fondamentales 2", [f121, f122])

    # --- UEM11 ---
    m111 = Module(
        "M111",
        "Architecture et administration des bases de données",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    m112 = Module(
        "M112",
        "Méthodes et Technologies d’Implémentation",
        coef=3,
        credit=5,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    uem11 = Unit("UEM11", "UE Méthodologie", [m111, m112])

    # --- UED11 ---
    d111 = Module(
        "D111",
        "Systèmes de Communication Vocaux et Vidéos",
        coef=2,
        credit=2,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    ued11 = Unit("UED11", "UE Découverte", [d111])

    # --- UET11 ---
    t111 = Module(
        "T111",
        "Cloud Computing",
        coef=1,
        credit=1,
        hours_tp=1,
        continous_percent=100,
        exam_percent=0,
    )
    uet11 = Unit("UET11", "UE Transversale", [t111])

    # Notes
    f111.set_grade(tp=12, exam=13)
    f112.set_grade(tp=14, exam=15)
    f121.set_grade(tp=10, exam=11)
    f122.set_grade(tp=13, exam=12)
    m111.set_grade(tp=14, exam=15)
    m112.set_grade(tp=13, exam=14)
    d111.set_grade(tp=15, exam=16)
    t111.set_grade(tp=14)

    semester1 = Semester("S1", "Premier Semestre", [uef11, uef12, uem11, ued11, uet11])

    #                      SEMESTRE 2

    f211 = Module(
        "F211",
        "Les Middlewares pour les systèmes répartis",
        coef=3,
        credit=6,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    f212 = Module(
        "F212",
        "Modélisation et Architectures logicielles",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    uef21 = Unit("UEF21", "UE Fondamentales 1", [f211, f212])

    f221 = Module(
        "F221",
        "Réseaux de la couche IP",
        coef=3,
        credit=6,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    f222 = Module(
        "F222",
        "Introduction au Machine Learning",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    uef22 = Unit("UEF22", "UE Fondamentales 2", [f221, f222])

    m211 = Module(
        "M211",
        "Infographie",
        coef=2,
        credit=3,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    m212 = Module(
        "M212",
        "Gestion de l'incertain",
        coef=2,
        credit=3,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    uem21 = Unit("UEM21", "UE Méthodologique", [m211, m212])

    d211 = Module(
        "D211",
        "Internet of Things",
        coef=2,
        credit=3,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60,
    )
    ued21 = Unit("UED21", "UE Découverte", [d211])

    t211 = Module(
        "T211",
        "Cybercriminalité",
        coef=1,
        credit=1,
        hours_tp=1,
        continous_percent=100,
        exam_percent=0,
    )
    uet21 = Unit("UET21", "UE Transversale", [t211])

    # Notes
    f211.set_grade(tp=12, exam=13)
    f212.set_grade(tp=11, exam=12)
    f221.set_grade(tp=14, exam=15)
    f222.set_grade(tp=12, exam=13)
    m211.set_grade(tp=13, exam=15)
    m212.set_grade(tp=14, exam=14)
    d211.set_grade(tp=15, exam=16)
    t211.set_grade(tp=13)

    semester2 = Semester("S2", "Deuxième Semestre", [uef21, uef22, uem21, ued21, uet21])

    def display_semester(semester):
        print("=" * 70)
        print(f"SEMESTER: {semester.title} ({semester.name})")
        print("=" * 70)

        failed_units = 0
        failed_modules = 0

        for unit in semester._units:
            unit_avg = unit.calculate_average()
            print(f"\n{unit.title} ({unit.name}) — Moyenne: {unit_avg:.2f}")
            if unit_avg >= 10:
                print(f"Unité validée (Crédits obtenus: {unit.calculate_credits()})")
            else:
                print(f"Unité en dette (Moyenne {unit_avg:.2f} < 10)")
                failed_units += 1
            print("-" * 70)
            for mod in unit._modules:
                mod_avg = mod.calculate_average()
                status = " Validé" if mod_avg >= 10 else " Dette"
                if mod_avg < 10:
                    failed_modules += 1
                print(
                    f"                    {mod.title} ({mod.name}) : {mod_avg:.2f} — {status}"
                )
            print("-" * 70)
        print("=" * 70)
        print(f"\nMoyenne finale du semestre : {semester.calculate_average():.2f}")
        print(f" Total crédits : {semester.calculate_credits()}")
        print(f" Nombre de dettes (modules) : {failed_modules}")
        print(f" Nombre de dettes (unités) : {failed_units}")
        print("=" * 70)

    display_semester(semester1)
    print("\n\n")
    display_semester(semester2)

    avg_year = (semester1.calculate_average() + semester2.calculate_average()) / 2
    print("\n" + "=" * 70)
    print(f" Moyenne Annuelle: {avg_year:.2f}")
    if avg_year >= 10:
        print(" Année validée")
    else:
        print(" Année non validée")
    print("=" * 70)

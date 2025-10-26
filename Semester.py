from AcademicElement import AcademicElement


class Semester(AcademicElement):
    def __init__(self, code, name, units):
        super().__init__(code, name)
        self._units = units

    def calculate_average(self):
        """Compute semester average based on its Units."""
        if not self._units:
            return 0

        total_weight = 0
        weighted_sum = 0

        for unit in self._units:
            avg = unit.calculate_average()
            coef_sum = sum(m.coef for m in unit._modules)
            weighted_sum += avg * coef_sum
            total_weight += coef_sum

        if total_weight == 0:
            return 0

        return weighted_sum / total_weight

    def calculate_credits(self):
        """Retourne la somme des crédits validés dans les unités du semestre."""
        if not self._units:
            return 0
        total_credits = 0
        for u in self._units:
            avg = u.calculate_average()
            if avg >= 10:
                total_credits += u.calculate_credits()
        return total_credits

    def display_info(self):
        """Afficher les informations du semestre."""
        print(f"Semester: {self.title} ({self.name})")
        print(f"Average: {self.calculate_average():.2f}")
        print(f"Credits: {self.calculate_credits()}")

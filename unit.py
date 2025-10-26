from AcademicElement import AcademicElement


class Unit(AcademicElement):

    def __init__(self, name: str = "", title: str = "", modules=[]):
        super().__init__(name, title)
        self._modules = modules  # List of Module objects

    def add_module(self, module):
        self.modules.append(module)

    def calculate_average(self):
        """Example of aggregation — combining module averages."""
        if not self._modules:
            return 0
        total = sum(m.calculate_average() * m.coef for m in self._modules)
        coef_sum = sum(m.coef for m in self._modules)
        return total / coef_sum

    def calculate_credits(self):
        """Polymorphism: different modules could override this behavior."""
        if not self._modules:
            return 0

        avg = self.calculate_average()
        if avg >= 10:
            total_credits = sum(m.credit for m in self._modules)
        else:
            total_credits = sum(m.calculate_credits() for m in self._modules)
        return total_credits

    def summary(self):
        result = f"Unit: {self.title} ({self.name})\n"
        result += f"Modules in this Unit:\n"
        for mod in self.modules:
            result += f"  - {mod.title} ({mod.name})\n"
        result += f"Unit Average: {self.calculate_average():.2f}\n"
        result += f"Total Credits Earned: {self.calculate_credits()}\n"
        return result

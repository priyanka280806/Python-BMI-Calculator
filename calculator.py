class BMI:
    def __init__(self, w, h):
        self.weight = w
        self.height = h

    def calculate_bmi(self):
        if self.weight <= 0 or self.height <= 0:
            raise ValueError("Enter valid weight and height!")

        return self.weight / (self.height ** 2)

    def get_bmi_category(self, bmi):
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal weight"
        elif bmi < 30:
            return "Overweight"
        elif bmi < 35:
            return "Obesity (Class I)"
        elif bmi < 40:
            return "Obesity (Class II)"
        else:
            return "Severe Obesity"
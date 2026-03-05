class BMICalculator:
    def __init__(self, weight, height, unit='metric'):
        self.weight = weight
        self.height = height
        self.unit = unit

    def calculate_bmi(self):
        if self.unit == 'metric':
            bmi = self.weight / (self.height ** 2)
        else:
            bmi = (self.weight / (self.height ** 2)) * 703
        return bmi

    def health_category(self, bmi):
        if bmi < 18.5:
            return 'Underweight'
        elif 18.5 <= bmi < 24.9:
            return 'Normal weight'
        elif 25 <= bmi < 29.9:
            return 'Overweight'
        else:
            return 'Obesity'

    def advice(self, category):
        advice_dict = {
            'Underweight': 'Eat a balanced diet and consult with a healthcare provider.',
            'Normal weight': 'Maintain your current eating habits and stay active.',
            'Overweight': 'Consider a balanced diet and regular exercise.',
            'Obesity': 'Consult with a healthcare provider for advice on weight management.'
        }
        return advice_dict.get(category, 'No advice available.')


if __name__ == '__main__':
    unit = input('Enter unit type (metric/imperial): ').strip().lower()
    weight = float(input('Enter weight: '))
    height = float(input('Enter height: '))

    bmi_calculator = BMICalculator(weight, height, unit)
    bmi = bmi_calculator.calculate_bmi()
    category = bmi_calculator.health_category(bmi)
    advice = bmi_calculator.advice(category)

    print(f'Your BMI is: {bmi:.2f}')
    print(f'Health category: {category}')
    print(f'Advice: {advice}')

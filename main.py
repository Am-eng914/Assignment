
from input import *
from logic import *
from output import *



running = True
error_msg = "Please input a valid score"

while running:
	try:
		name, score = get_student_data()
		grade = calculate_grade(score)
		display_result(name, score, grade)
	
	except:
		print(error_msg)
	
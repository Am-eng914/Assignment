

def calculate_grade(score):
	if score >= 50:
		print("You passed")
		
		if score >= 70 and score <= 100:
			return "A"
		elif score >= 60 and score <= 69:
			return "B"
		elif score >= 50 and score <= 59:
			return "C"
	
	else:
		print("You failed")
		
		if score >= 45 and score <= 49:
			return "D"
		elif score >= 40 and score <= 44:
			return "E"
		else:
			return "F"
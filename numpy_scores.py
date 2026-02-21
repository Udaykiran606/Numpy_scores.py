import numpy as np
data = np.random.seed(42)
scores = np.random.randint(50,101,size=(5,4))
print(f'Students in rows and Subject marks in column: {scores}\n')

third_student_second_subject = scores[2][1]
print(f'Score of the 3rd student in the 2nd subject: {third_student_second_subject}\n')

all_scores_last_two_students = scores[-2:,:]
print(f' All scores of the last 2 students: {all_scores_last_two_students}\n')

all_scores_for_first_3_students_in_subjects_2_and_3 = scores[0:3, 1:3]
print(f'All scores for first 3 students in subjects 2 and 3: {all_scores_for_first_3_students_in_subjects_2_and_3}\n')


# Column-wise mean (average score per subject), rounded to 2 decimal places
column_means = np.mean(scores, axis=0).round(2)
print("Column-wise means (per subject):", column_means)

# Add curve [5, 3, 7, 2] to every student's row using broadcasting
curve = np.array([5, 3, 7, 2])
curved_scores = np.minimum(scores + curve, 100)  # Cap at 100 it means numbers should not exceed 100
print("\nCurved scores (capped at 100):")
print(curved_scores)

# Row-wise max of curved_scores (best subject score per student)
row_maxes = np.max(curved_scores, axis=1)
print("Row-wise max (best score per student):", row_maxes)

row_max = np.max(curved_scores, axis= 1)
print(f'Row-wise max (best subject per student):{row_max}\n')

row_mins = np.min(curved_scores, axis=1, keepdims=True)
row_maxs = np.max(curved_scores, axis=1, keepdims=True)
normalized_scores = (curved_scores - row_mins) / (row_maxs - row_mins)
print("Row-wise min-max normalized scores (0-1 scale):")
print(normalized_scores)
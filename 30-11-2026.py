'''Check scholarship eligibility:
an applicant needs marks of at least 85 and
family income below 500000;
distinguish applicants who meet the marks requirement
but not the income requirement.'''

marks = int(input('Enter marks: '))
family_income = int(input('Enter family income: '))

if marks >=85 and family_income <= 500000:
    print('Applicant: Yes')
else:
    print('Applicant: No')
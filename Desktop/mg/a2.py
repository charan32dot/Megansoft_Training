#1st approach ( using none as replacement for default list )

def register_skill(skill, user_skills=None):

    if user_skills is None:
        user_skills = []

    user_skills.append(skill)

    return user_skills


print("Karthik:", register_skill("Python"))
print("Charan:", register_skill("Gen AI"))

#2nd approach ( create new list inside function)

def register_skill(skill):

    user_skills = []

    user_skills.append(skill)

    return user_skills


print("Martin:", register_skill("Python"))
print("Abhinav:", register_skill("Gen AI"))

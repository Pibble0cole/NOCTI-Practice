people = []
temp_list = []
age_total = 0
people_total = 0
current_year = 2026
current_month = 3

with open("records1.txt", "r") as file:
    people = file.readlines()

for person in people:
    person.strip()
    temp = person.split(",")
    temp = temp[1].strip()
    temp.split("-")
    year = temp[:4]
    people_total = people_total +1
    age_temp = int(current_year) - int(year)
    temp_list.append(int(age_temp))
    age_total = sum(temp_list)

    print(person)

avg_age = age_total / people_total
print("total people: ",people_total," average age: ",avg_age)

                


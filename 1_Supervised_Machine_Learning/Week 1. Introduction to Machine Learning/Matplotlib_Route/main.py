import matplotlib.pyplot as plt
import numpy as np


# # print(plt.matplotlib.__version__)
# # x = np.array([2023, 2024, 2025, 2026, 2027])
# # y = np.array([15, 22, 43, 22, 100])

# လူမျိုုး = np.array(['ကချင်', 'ကယား', 'ကရင်', 'ချင်း', 'ဗမာ', 'မွန်', 'ရခိုင်', 'ရှမ်း'])
# လူဉီးရေ = np.array([15025, 2525151, 1416161, 1661515, 1719127, 1515151, 3625981, 6547892])
# plt.plot(လူမျိုုး, လူဉီးရေ) #This is a line plot
# plt.xlabel('Races')
# plt.ylabel('Population')
# plt.title('Most Populous Ethnic Groups in Myanmar')
# plt.show()

#### Plot Customization
## Labels, Title
# x = np.array([2023, 2024, 2025, 2026, 2027])
# y = np.array([15, 22, 43, 22, 40])
# y2 = np.array([10, 50, 15, 74, 14])
# y3 = np.array([5, 40, 65, 20, 85])

# plt.xticks(x)

# plt.tick_params(axis='both', color = 'blue')

# plt.plot(x, y, marker='o', markersize=5, markerfacecolor='yellow',
#          markeredgecolor='red', linewidth=2, color='green')

# plt.plot(x, y2, marker='o', markersize=5, markerfacecolor='blue',
#          markeredgecolor='black', linewidth=2, color='purple')

# plt.plot(x, y3, marker='o', markersize=5, markerfacecolor='orange',
#          markeredgecolor='brown', linewidth=2, color='pink')


# plt.xlabel('Years', fontsize = 15, color = 'black', fontweight = 'bold', fontfamily = 'serif')
# plt.ylabel('Values', fontsize = 15, color = 'black', fontweight = 'bold', fontfamily = 'serif')
# plt.title('Class Size Plot', fontsize = 25,
#                color = 'skyblue', fontweight = 'bold', fontfamily = 'serif')



# plt.show()

### grid
#gird() =  Helps make the plot more readable by adding a grid to the background of the plot. It can be customized in terms of color, line style, and width.

# x = [1, 2, 3, 4, 5]
# # x2 = [23, 45, 67, 89, 100]
# # x3 = [12, 34, 56, 78, 90]
# y = [2, 4, 6, 8, 10]
# # y2 = [1, 3, 5, 7, 9]
# # y3 = [7, 42, 23, 56, 89]
# # y4 = [16, 13, 45, 67, 89]
# # y5 = [19,55, 33, 77, 99]

# plt.grid(axis = 'both', color = 'gray', linewidth = 0.5, linestyle = '--', alpha = 0.7)

# plt.plot(x,y)
# # plt.plot(x2,y2)
# # plt.plot(x3,y3)
# # plt.plot(x,y4)
# # plt.plot(x2,y5)
# # plt.plot(x3,y5)
# plt.show()


## Bar chart
# barchart = compare the population of different ethnic groups in Myanmar using a bar chart.

# categories = ['Kachin', 'Kayah', 'Kayin', 'Chin', 'Bamar', 'Mon', 'Rakhine', 'Shan']
# population = np.array([1502557, 252151, 1416161, 1661515, 4719127, 1515151, 362981, 657892])

# plt.bar(categories, population, color=['red', 'blue', 'green', 'orange', 'purple', 'brown', 'pink', 'gray'], alpha=0.7)

# plt.yticks(np.arange(0, 8000000, 1000000))
# plt.xticks(rotation=45)

# plt.title('Population of Different Ethnic Groups in Myanmar', fontsize=16, color='blue', fontweight='bold')
# plt.xlabel('Ethnic Groups', fontsize=14, color='black', fontweight='bold')
# plt.ylabel('Population', fontsize=14, color='black', fontweight='bold')
# plt.show()

## Pie chart
# piechart = visualize the distribution of different engineering majors in a university using a pie chart.

# categories = ['Civil Engineering', 'Mechanical Engineering', 'Electrical Engineering', 'Computer Engineering', 'Chemical Engineering', 'Mechatronics Engineering', 'Environmental Engineering', 'Biomedical Engineering']
# students =  np.array([225, 152,321,241, 198, 175, 142, 98])

# colors =  ['purple', 'red', 'yellow', 'brown', 'orange', 'blue', 'green', 'teal']
# plt.pie(students, labels = categories, 
#         autopct='%1.1f%%', colors=colors,
#         explode=[0.1,0.1,0,0,0,0,0.1,0.2], shadow=True,
#         startangle= 0)
# plt.title("West Yangon Technological University")
# plt.show()

### Scatter Graphs

# Scatter Graphos = Shows the relationships between the two variables!!
# x = np.array([0, 2,1,3,4,5,3,7,7,8]) # Hours studied
# y = np.array([55,80, 60 , 90 , 100, 110, 55, 115 , 100 , 120 ]) # Grades


# x2 = np.array([2, 4,2,5,7,1,5,1,6,4]) # Hours studied
# y2 = np.array([25, 10, 50 , 40 , 10, 50, 95, 15 , 58 , 87 ]) # Grades

# plt.scatter(x, y, color="skyblue", alpha = 0.7 , s = 100, label = "Genius")
# plt.scatter(x2, y2, color="red", alpha = 0.7 , s = 100, label = "Idiots")

# plt.title ("Test Scores"),
# plt.xlabel("Hours Studied")
# plt.ylabel("Grade")
# plt.legend()
# plt.show()

### Histogram

# np.random.seed(42)

# scores = np.random.normal(loc=60, scale=5, size=120)
# scores = np.clip(scores, 0, 100)

# plt.hist(scores, bins=10, color="lightgreen", edgecolor="black")
# plt.title("Exam Scores")
# plt.xlabel("Score")
# plt.ylabel("Number of Students")
# plt.show()

## pandas and matplotlibe
import pandas as pd

try:
    df = pd.read_csv("data.csv")
    print("Loaded data.csv successfully! Rows:", len(df))
except FileNotFoundError:
    print("data.csv မတွေ့သေးလို့ ဗီဒီယိုထဲက Type1 တန်ဖိုး ၄ မျိုးနဲ့ partial demo DataFrame သုံးထားပါတယ်။")
    demo_types = ["Water"] * 28 + ["Normal"] * 22 + ["Poison"] * 14 + ["Fire"] * 12
    df = pd.DataFrame({"Type1": demo_types})


type_count = df["Type1"].value_counts(ascending=True)
print("\nType counts:")
print(type_count)

plt.barh(type_count.index, type_count.values, color="#03dffc", edgecolor="black")
plt.title("Number of Pokémon by Primary Type")
plt.xlabel("Count")
plt.ylabel("Type")
plt.tight_layout()
plt.show()